"""Positive control (reviewer points 9, 10): the same perturbation protocol on a transformer given a
continuous feedback path from its output back to its input, so that cross-depth feedback no longer has to pass
through a discrete token.

Teacher forcing throughout (tokens fixed to the unperturbed greedy continuation). Input embedding at position t:
  soft   : e_t = (1 - lam) * Emb[tok_t] + lam * softmax(logits_{t-1}) @ Emb       (soft-token feedback)
  hidden : e_t = Emb[tok_t] + lam * ||Emb[tok_t]|| * h_final_{t-1} / ||h_final_{t-1}||  (internal state feedback)
lam = 0 reproduces the standard model, where downward change under teacher forcing is exactly zero.
Downward change = mean relative change of residual states at depth <= l at positions > p (as in llm_reentry.py).
Also recorded: whether the perturbation changed the argmax token at any later position (it cannot change the
input tokens, which are forced).
"""
import sys, time, os
import numpy as np, pandas as pd, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from llm_reentry import PROMPTS, T_GEN, greedy, Perturb_single

torch.set_grad_enabled(False)


def forward_fb(model, ids, mode, lam, want_hidden=False):
    """Sequentially build input embeddings with feedback, then one full pass. Returns logits, hidden states."""
    Emb = model.gpt_neox.embed_in.weight; tok_e = Emb[ids[0]]  # (N, d)
    N = ids.shape[1]; e = tok_e.clone()
    if lam > 0:
        for t in range(1, N):
            out = model(inputs_embeds=e[:t].unsqueeze(0), output_hidden_states=(mode == 'hidden'))
            if mode == 'soft':
                pr = torch.softmax(out.logits[0, -1], -1); e[t] = (1 - lam) * tok_e[t] + lam * (pr @ Emb)
            else:
                hf = out.hidden_states[-1][0, -1]; e[t] = tok_e[t] + lam * tok_e[t].norm() * hf / hf.norm()
    out = model(inputs_embeds=e.unsqueeze(0), output_hidden_states=True)
    return out.logits[0], torch.stack(out.hidden_states)[:, 0]


def run(name, rev, mode, lams, n_prompts, layers_frac=(0.25, 0.5, 0.75), alphas=(0.5, 2.0), n_dir=2, seed=0):
    tok = AutoTokenizer.from_pretrained(name)
    model = AutoModelForCausalLM.from_pretrained(name, revision=rev).eval()
    blocks = model.gpt_neox.layers; L = len(blocks); d = model.config.hidden_size; rows = []
    for lam in lams:
        g = torch.Generator().manual_seed(seed)
        for pr in PROMPTS[:n_prompts]:
            pid = tok(pr, return_tensors='pt').input_ids; p = pid.shape[1] - 1
            base = greedy(model, pid, T_GEN)
            lg0, H0 = forward_fb(model, base, mode, lam)
            for lf in layers_frac:
                l = max(1, int(round(lf * L)))
                for a in alphas:
                    for _ in range(n_dir):
                        v = torch.randn(d, generator=g); v = v / v.norm() * a * H0[l, p].norm()
                        hk = blocks[l].register_forward_pre_hook(Perturb_single(v, p), with_kwargs=True)
                        lg1, H1 = forward_fb(model, base, mode, lam); hk.remove()
                        R = ((H1 - H0).norm(dim=-1) / H0.norm(dim=-1).clamp_min(1e-6))[:, p + 1:]
                        amax = (lg1[p:-1].argmax(-1) != lg0[p:-1].argmax(-1)).float()
                        rows.append(dict(model=name.split('/')[-1], revision=rev, mode=mode, lam=lam, layer=l, alpha=a,
                                         down_forced=R[:l + 1].mean().item(), down_layer0=R[0].mean().item(),
                                         up_forced=R[l + 1:].mean().item(), argmax_change_frac=amax.mean().item()))
        print(name, mode, lam, f'{np.mean([r["down_forced"] for r in rows if r["lam"]==lam]):.4f}', flush=True)
    return rows


if __name__ == '__main__':
    torch.set_num_threads(2)
    out = sys.argv[1]; rows = []
    t = time.time()
    # 4 prompts x 3 layers x 2 amplitudes x 2 directions = 48 trials per condition
    for mode, lams in (('soft', (0.0, 0.1, 0.3)), ('hidden', (0.1, 0.3))):
        rows += run('EleutherAI/pythia-160m', 'main', mode, lams, 4); pd.DataFrame(rows).to_csv(out, index=False)
    print(f'{time.time()-t:.0f}s')
    df = pd.DataFrame(rows)
    df['no_argmax_change'] = df.argmax_change_frac == 0
    print(df.groupby(['model', 'mode', 'lam']).agg(n=('down_forced', 'size'), down=('down_forced', 'mean'), down_min=('down_forced', 'min'),
          down0=('down_layer0', 'mean'), up=('up_forced', 'mean'), amax=('argmax_change_frac', 'mean'), n_noflip=('no_argmax_change', 'sum')).round(4).to_string())
    nf = df[df.no_argmax_change]
    print('no-argmax-change trials:'); print(nf.groupby(['mode', 'lam']).down_forced.agg(['size', 'mean', 'min']).round(4).to_string())
