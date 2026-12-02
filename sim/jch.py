"""Jaynes-Cummings-Hubbard (JCH) lattice Hamiltonian builders (QuTiP).

Each site = one cavity mode (truncated Fock space, `nphot` levels) coupled to one
two-level emitter with strength g. Sites are coupled by photon hopping J.

Convention: H = sum_i [ wc*a_i^dag a_i + wa*sm_i^dag sm_i + g*(a_i^dag sm_i + a_i sm_i^dag) ]
               - J * sum_<ij> (a_i^dag a_j + h.c.)
"""
import qutip as qt


def _embed_local(local, i, N, dsite):
    """Embed a single-site operator (on cavity x atom space) into the N-site space."""
    return qt.tensor([local if j == i else qt.qeye(dsite) for j in range(N)])


def site_ops(nphot):
    a = qt.destroy(nphot)
    sm = qt.sigmam()
    a_loc = qt.tensor(a, qt.qeye(2))          # cavity lowering on a site
    sm_loc = qt.tensor(qt.qeye(nphot), sm)     # emitter lowering on a site
    num_loc = qt.tensor(a.dag() * a, qt.qeye(2))
    e_loc = qt.tensor(qt.qeye(nphot), sm.dag() * sm)
    return a_loc, sm_loc, num_loc, e_loc


def jc_site(g, wc, wa, nphot):
    """Single-site Jaynes-Cummings Hamiltonian + operators."""
    a_loc, sm_loc, num_loc, e_loc = site_ops(nphot)
    H = wc * num_loc + wa * e_loc + g * (a_loc.dag() * sm_loc + a_loc * sm_loc.dag())
    return H, a_loc, sm_loc


def jch_chain(N, g, J, wc, wa, nphot, ring=False):
    """N-site JCH chain (open, or ring if ring=True). Returns (H, list of a_i, list of sm_i)."""
    a_loc, sm_loc, num_loc, e_loc = site_ops(nphot)
    dsite = nphot * 2
    a_ops, sm_ops = [], []
    H = 0
    for i in range(N):
        ai = _embed_local(a_loc, i, N, dsite)
        smi = _embed_local(sm_loc, i, N, dsite)
        ni = _embed_local(num_loc, i, N, dsite)
        ei = _embed_local(e_loc, i, N, dsite)
        H = H + wc * ni + wa * ei + g * (ai.dag() * smi + ai * smi.dag())
        a_ops.append(ai)
        sm_ops.append(smi)
    pairs = [(i, i + 1) for i in range(N - 1)]
    if ring and N > 2:
        pairs.append((N - 1, 0))
    for i, j in pairs:
        H = H - J * (a_ops[i].dag() * a_ops[j] + a_ops[j].dag() * a_ops[i])
    return H, a_ops, sm_ops
