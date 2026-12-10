"""Time-folded wiring graph of a decoder-only transformer, scored with the same reentry metrics.

Nodes: token embedding (E), each attention head (L x H), each MLP (L), unembedding (U).
Edges (residual stream): E -> every block; every block -> every block in a later layer (heads -> MLP of same layer
in sequential-attention models); every block -> U. Attention to earlier positions (KV cache) reads the residual
stream of layers below, so folding over time adds no depth-backward edge.
Autoregressive loop: U -> E (the sampled token), the only edge that points back down the hierarchy.
Edge weight 1 for residual edges; the AR edge gets weight w_ar (0 = one forward pass).
"""
import sys
import numpy as np, pandas as pd, scipy.sparse as sp
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from reentry_v2 import metrics, run  # noqa

MODELS = {'GPT-2 small': (12, 12), 'GPT-2 medium': (24, 16), 'Pythia-1B': (16, 8), 'Llama-2-70B-like': (80, 64)}


def graph(L, H, w_ar=1.0):
    ids = {'E': 0}; k = 1
    for l in range(L):
        for h in range(H): ids[(l, 'h', h)] = k; k += 1
        ids[(l, 'mlp')] = k; k += 1
    ids['U'] = k; n = k + 1
    layer = {v: (-1 if key == 'E' else (L + 1 if key == 'U' else key[0] + (0.5 if key[1] == 'mlp' else 0))) for key, v in ids.items()}
    src, dst, w = [], [], []
    nodes = list(ids.values())
    for a in nodes:
        for b in nodes:
            if layer[a] < layer[b]:
                src.append(a); dst.append(b); w.append(1.0)
    if w_ar > 0:
        src.append(ids['U']); dst.append(ids['E']); w.append(w_ar)
    return sp.csr_matrix((w, (src, dst)), shape=(n, n))


if __name__ == '__main__':
    rows = []
    for name, (L, H) in MODELS.items():
        for w_ar in (0.0, 1.0):
            W = graph(L, H, w_ar)
            try:
                r = metrics(W)
            except Exception as ex:
                r = dict(error=str(ex))
            r.update(system=f'{name} ({"single pass" if w_ar == 0 else "with autoregressive loop"})', clade='Transformer LLM', resolution='component')
            # short-cycle density: reciprocated pairs and directed 3-cycles per node
            B = (W > 0).astype(float)
            r['cycles2_per_node'] = B.multiply(B.T).nnz / 2 / W.shape[0]
            r['cycles3_per_node'] = float((B @ B @ B).diagonal().sum() / 3 / W.shape[0])
            rows.append(r)
    df = pd.DataFrame(rows); df.to_csv(sys.argv[1] if len(sys.argv) > 1 else 'transformer.csv', index=False)
    pd.set_option('display.width', 250); pd.set_option('display.max_columns', 40)
    print(df.round(4).T)
