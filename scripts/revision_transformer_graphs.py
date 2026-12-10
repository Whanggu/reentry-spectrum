"""Reviewer point 8 and positive controls: transformer graph construction sensitivity, and architectures with
internal recurrence scored with the same metrics."""
import sys, os
import numpy as np, pandas as pd, scipy.sparse as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reentry_v2 import metrics
from transformer_graph import graph


def from_edges(n, edges):
    s, t, w = zip(*edges); return sp.csr_matrix((w, (s, t)), shape=(n, n))


def layer_graph(L, w_ar=0.0, loop=None, feedback=False):
    """Layer-level graph: E, blocks 1..L, U; residual edges from every layer to every later one.
    loop=(a, b): blocks a..b are iterated (looped / recurrent-depth transformer): dense edges b -> a.
    feedback=True: every block also projects to the block below (hierarchical RNN with top-down feedback)."""
    n = L + 2; ed = [(i, j, 1.0) for i in range(n) for j in range(i + 1, n)]
    if w_ar: ed.append((n - 1, 0, w_ar))
    if loop: ed.append((loop[1], loop[0], 1.0))
    if feedback: ed += [(i, i - 1, 1.0) for i in range(2, L + 1)]
    return from_edges(n, ed)


def looped_component(L, H, a, b):
    """Component graph (heads + MLP per layer) with blocks of layers a..b iterated: every node of layer b
    projects to every node of layer a."""
    W = graph(L, H, 0.0).tolil()
    lay = lambda l: [1 + l * (H + 1) + k for k in range(H + 1)]
    for i in lay(b):
        for j in lay(a): W[i, j] = 1.0
    return W.tocsr()


rows = []
def add(name, family, W, note=''):
    r = metrics(W); B = (W > 0).astype(float)
    r['cycles3_per_node'] = float((B @ B @ B).diagonal().sum() / 3 / W.shape[0])
    r.update(system=name, family=family, note=note, total_weight=float(W.sum())); rows.append(r)

L, H = 12, 12  # GPT-2 small
G0 = graph(L, H, 0.0); kE = int((G0[0] > 0).sum()); m = G0.nnz
add('GPT-2 small component graph, single pass', 'transformer', G0)
for w, lab in [(1.0, 'unit weight'), (kE, 'weight = out-degree of embedding node'), (m / (L + 1), 'weight = mean outflow of one layer'), (m / 10, 'weight = 10% of all residual weight')]:
    add(f'GPT-2 small component graph + AR edge', 'transformer', graph(L, H, w), f'AR {lab} ({w:.0f})')
add('GPT-2 small layer graph, single pass', 'transformer', layer_graph(L))
add('GPT-2 small layer graph + AR edge', 'transformer', layer_graph(L, w_ar=1.0), 'AR unit weight')
add('GPT-2 small layer graph + AR edge', 'transformer', layer_graph(L, w_ar=L + 1.0), 'AR weight = out-degree of embedding')
# positive controls
add('Looped transformer (layers 4-8 iterated), component graph', 'recurrent control', looped_component(L, H, 4, 8))
add('Looped transformer (layers 4-8 iterated), layer graph', 'recurrent control', layer_graph(L, loop=(5, 9)))
add('Hierarchical RNN with top-down feedback, layer graph', 'recurrent control', layer_graph(L, feedback=True))
df = pd.DataFrame(rows)
cols = ['system', 'family', 'note', 'n', 'm', 'reciprocity', 'scc_frac', 'rho_norm', 'F0', 'back_frac', 'cycles3_per_node', 'total_weight']
df[cols].to_csv(sys.argv[1], index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 60)
print(df[cols].round(4).to_string())
