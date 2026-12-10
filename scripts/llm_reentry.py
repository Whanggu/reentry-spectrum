"""Effective reentry in a decoder-only transformer, measured by causal perturbation.

Perturb the residual stream entering layer l at the last prompt position p (random direction,
norm = alpha * ||h||). Then measure how the perturbation spreads over (layer, later position):
  forced : continuation tokens fixed to the unperturbed greedy output (teacher forcing).
  free   : greedy generation re-run with the perturbation present, so a changed token can feed back.
'Downward' influence = relative change in residual states at depth <= l (hidden_states[0..l]) at positions > p.
Under forcing this is zero by construction (causal masking + strictly upward residual flow); under free
running it can only arrive through the sampled token.  PCI-like index: Lempel-Ziv complexity of the
binarised (layer x position) response matrix, normalised by its source entropy (Casali et al. 2013).
"""
import sys, json, math, time
import numpy as np, torch
from transformers import AutoModelForCausalLM, AutoTokenizer

torch.set_grad_enabled(False)
PROMPTS = ["The old man walked slowly to the", "In the morning, the children went to", "The scientist looked at the data and",
           "When the rain stopped, we decided to", "She opened the letter and began to", "The capital of France is a city that",
           "After dinner, the family sat down and", "The doctor told the patient that he", "Under the bridge, there was a small",
           "Music can make people feel"]
T_GEN = 16


def lz76(s):
    i, k, l, c, n = 0, 1, 1, 1, len(s)
    if n < 2: return n
    k_max = 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n: c += 1; break
        else:
            k_max = max(k, k_max); i += 1
            if i == l:
                c += 1; l += k_max
                if l + 1 > n: break
                i, k, k_max = 0, 1, 1
            else:
                k = 1
    return c


def pci_like(B):
    s = ''.join('1' if x else '0' for x in B.ravel()); n = len(s); p1 = s.count('1') / n
    if p1 in (0, 1): return 0.0
    H = -(p1 * math.log2(p1) + (1 - p1) * math.log2(1 - p1))
    return lz76(s) * math.log2(n) / (n * H)


class Perturb:
    def __init__(self): self.delta = None; self.pos = None
    def __call__(self, module, args, kwargs):
        if self.delta is None: return None
        h = args[0] if args else kwargs['hidden_states']
        if h.shape[1] > self.pos:
            h = h.clone(); h[0, self.pos] += self.delta
            if args: return (h,) + tuple(args[1:]), kwargs
            kwargs['hidden_states'] = h; return args, kwargs
        return None


def greedy(model, ids, T):
    for _ in range(T):
        nxt = model(ids).logits[0, -1].argmax()
        ids = torch.cat([ids, nxt.view(1, 1)], 1)
    return ids


def hs(model, ids):
    return torch.stack(model(ids, output_hidden_states=True).hidden_states)[:, 0]  # (L+1, seq, d)


def run(model_name, revision, layers_frac=(0.25, 0.5, 0.75), alphas=(0.5, 2.0), n_dir=2, seed=0):
    tok = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name, revision=revision).eval()
    blocks = model.gpt_neox.layers; L = len(blocks); d = model.config.hidden_size
    g = torch.Generator().manual_seed(seed); rows = []
    for pr in PROMPTS:
        pid = tok(pr, return_tensors='pt').input_ids; p = pid.shape[1] - 1
        base_ids = greedy(model, pid, T_GEN); H0 = hs(model, base_ids)
        for lf in layers_frac:
            l = max(1, int(round(lf * L)))
            for a in alphas:
                for _ in range(n_dir):
                    v = torch.randn(d, generator=g); v = v / v.norm() * a * H0[l, p].norm()
                    # which block receives the perturbation: hook fires on every block, so gate by layer index
                    # attach the perturbation to block l only
                    hl = blocks[l].register_forward_pre_hook(Perturb_single(v, p), with_kwargs=True)
                    Hf = hs(model, base_ids)
                    free_ids = greedy(model, pid, T_GEN); Hr = hs(model, free_ids)
                    hl.remove()
                    norm0 = H0.norm(dim=-1).clamp_min(1e-6)
                    Rf = ((Hf - H0).norm(dim=-1) / norm0)[:, p + 1:]
                    Rr = ((Hr - H0).norm(dim=-1) / norm0)[:, p + 1:]
                    flip = (free_ids[0, p + 1:] != base_ids[0, p + 1:]).float().mean().item()
                    first_flip = int((free_ids[0, p + 1:] != base_ids[0, p + 1:]).nonzero()[0, 0]) if flip > 0 else -1
                    thr = 0.05
                    rows.append(dict(model=model_name.split('/')[-1], revision=revision, L=L, layer=l, alpha=a,
                                     down_forced=Rf[:l + 1].mean().item(), up_forced=Rf[l + 1:].mean().item(),
                                     down_free=Rr[:l + 1].mean().item(), up_free=Rr[l + 1:].mean().item(),
                                     token_change_frac=flip, first_flip=first_flip,
                                     pci_forced=pci_like((Rf > thr).numpy()), pci_free=pci_like((Rr > thr).numpy())))
    return rows


class Perturb_single:
    def __init__(self, v, pos): self.v = v; self.pos = pos
    def __call__(self, module, args, kwargs):
        h = args[0] if args else kwargs['hidden_states']
        if h.shape[1] > self.pos:
            h = h.clone(); h[0, self.pos] += self.v
            if args: return (h,) + tuple(args[1:]), kwargs
            kwargs['hidden_states'] = h; return args, kwargs
        return None


if __name__ == '__main__':
    import pandas as pd
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('models', nargs='+', help='name@revision')
    ap.add_argument('--n_prompts', type=int, default=10); ap.add_argument('--alphas', type=float, nargs='+', default=[0.5, 2.0])
    ap.add_argument('--n_dir', type=int, default=2); a = ap.parse_args()
    PROMPTS[:] = PROMPTS[:a.n_prompts]; out = a.out; allrows = []
    for name, rev in [m.split('@') for m in a.models]:
        t = time.time(); r = run(name, rev, alphas=tuple(a.alphas), n_dir=a.n_dir); allrows += r
        print(name, rev, f'{time.time()-t:.0f}s', flush=True)
        pd.DataFrame(allrows).to_csv(out, index=False)
    df = pd.DataFrame(allrows)
    print(df.groupby(['model', 'revision', 'layer']).mean(numeric_only=True)[['down_forced', 'down_free', 'up_forced', 'up_free', 'token_change_frac', 'pci_forced', 'pci_free']].round(4))
