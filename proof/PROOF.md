# Exact structurally symmetric circuits for arbitrary finite permutation groups
**Q3862. Answer: yes.** Every Γ-equivariant unitary on a finite set X of active qubits has an exact Γ-symmetric circuit over the allowed gate set, with every workspace qubit returned to zero. More quantitatively, if the target has an unrestricted exact circuit of s one-qubit/CNOT gates, the symmetric implementation uses O(|Γ|(|X|+s+1)) gates, O(|Γ|(|X|+1)) workspace qubits, and depth O(s+1). No claim of polynomial overhead in |X| independent of |Γ| is made.

**Source.** Castro-Silva, Gur, and Strelchuk, [*Symmetric Quantum Computation*, ITCS 2026, §5, p. 35:8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.35/LIPIcs.ITCS.2026.35.html#S5): “can we perform arbitrary Γ-symmetric unitaries using Γ-symmetric circuits?” The [full arXiv v2](https://arxiv.org/abs/2501.01214v2) gives the gate and layer definitions (Definitions 9–12, pp. 16–18), asks the question in §1.5, and gives a special theorem for partition-permutation groups (Theorem 12). The published proceedings and current arXiv revision were checked on November 29, 2026.

## 1. Set-up and a symmetric reference register
Write n=|X| and m=|Γ|. Write R(g) for the qubit permutation moving a bit at x to position g(x). Use flag wires f_g, g∈Γ, and a data block B_g with qubits b_(g,x), x∈X for each g. For h∈Γ extend its active action to all these wires by
```
a_x → a_{h(x)},    f_g → f_{hg},    b_(g,x) → b_(hg,x).
```
The index x *inside* a block does not move. Other scratch wires described below are fixed by Γ.

On the flags, prepare the exact weight-one state m^(-1/2)∑_g |e_g⟩, where only f_g is 1 in e_g. This is the k=1 case of the authors' full-version Lemma 11. Here is an explicit constant-depth preparation: choose p such that mp(1−p)^(m−1)=1/4, possible by continuity between 0 and 1/m (for m≥2 the latter gives (1−1/m)^(m−1)≥e^(−1)>1/4; for m=1 use p=1/4). Apply the same rotation |0⟩↦√(1−p)|0⟩+√p|1⟩ to all flags. The resulting state |v⟩ has weight-one component |W⟩/2 and complementary component √3|bad⟩/2. Flip the phase of weight one, then apply 2|v⟩⟨v|−I. Indeed the overlap of |v⟩ with the phase-flipped state is 1/2, so this reflection yields exactly |W⟩. A weight phase is realized by an equality flip into a single fixed scratch bit, Z on that bit, and undoing the flip. Conjugating the weight-zero reflection by the product rotation implements the reflection about |v⟩ (weight-zero phase flip gives its negative; the exact sign is obtained by an additional −I on the scratch bit). All layers are invariant under every flag permutation and the scratch ends zero.

## 2. Coherent move into the selected block
Let V be these two consecutive layers:
1. For all g,x, apply Toffoli with controls f_g,a_{g(x)} and target b_(g,x).
2. For all g,x, apply Toffoli with controls f_g,b_(g,x) and target a_{g(x)}.

These are allowed threshold-2 flips on two controls. Within each layer, the controls and targets belong to disjoint classes of wires. Gates commute even when several share a target because all they do is XOR functions of unchanged bits. The action of h sends each gate indexed (g,x) to the one indexed (hg,x); entire layers are invariant on the full Hilbert space, not just on the one-hot sector.

If the flags equal e_g and all blocks begin zero, layer 1 writes each active basis bit into block g in position x when the active bit is in position g(x). Layer 2 XORs these written bits back into their original positions, setting all active bits to zero. On arbitrary quantum inputs this is a move, not a retained copy: by linearity it leaves the active register exactly |0^n⟩ and block g in state R(g)^(-1)|ψ⟩, without disturbing the flags or other blocks. These claims hold for the input entangled with an arbitrary reference as well. The inverse V† has the same invariant layers in reverse order and moves arbitrary data back, applying R(g) on return.

## 3. Run the target circuit and uncompute the reference
Fix any unrestricted exact circuit for U using one-qubit gates and CNOTs (which exactly generate all finite-qubit unitaries; see [Barenco et al., 1995, §8](https://arxiv.org/abs/quant-ph/9503016)). Run the same ordered circuit in every B_g controlled by f_g. Controlled CNOT is a Toffoli. For a controlled one-qubit U₀, use its spectral decomposition U₀=S diag(e^(iα),e^(iβ)) S†. The controlled diagonal is a phase diag(1,e^(iα)) on the flag and a phase e^(i(β−α)) on |11⟩. The latter is implemented by CNOT into the target between opposite half-angle target phases, with compensating half-angle flag and target phases: if flag c and target t, ct=(c+t−(c XOR t))/2. Conjugate by S on the target. This preserves the exact phase, not just phase modulo a branch-dependent scalar. Every elementary step is performed in parallel on disjoint flag/block sets, and h merely permutes the copies of that step.

Next apply V†. On branch e_g the active result is
```
R(g) U R(g)^(-1)|ψ⟩ = U|ψ⟩,
```
and all block wires are zero. Because this result is *identical* on every branch, the flags factor back out in precisely |W⟩. Invert the weight-one preparation to return them and the scratch to zero. No measurement, postselection, approximation, or unresolved garbage is used. All layers have the single consistent action specified above. This proves the assertion including when Γ is trivial (the empty active register, if used, needs only a scalar phase on a scratch qubit). Counting gates gives O(m(n+s+1)), counting workspace gives O(m(n+1)), and depth is O(s+1).

## Scope and comparison
The known Dicke-state primitive is not claimed new. The additional ingredients are the gate-by-gate regular-action routing, coherent clearing of arbitrary active data, and clean unitary return. The [November follow-up, *Entanglement Lower Bounds for Symmetric Quantum Circuits*, §2.6 and Theorem 1.4](https://arxiv.org/html/2611.22621#S2.SS6), also uses coherent orderings, but simulates bounded-error decision on classical graph inputs; its random labels may collide, the construction copies basis inputs, and the label register is retained. Its stated theorem does not provide exact action on arbitrary input states or clean workspace. The original partition-group theorem does not cover arbitrary subgroups. Scoped searches for the exact published question and exact symmetric synthesis with clean ancillas found no matching prior result. Priority is not certified. The proof does not resolve optimal overhead or simulation in a different gate model. Run check.py for an exact finite diagnostic of routing and structural invariance, not a substitute for the proof.
