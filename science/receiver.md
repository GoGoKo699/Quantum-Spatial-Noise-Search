# Reading the profile in a single successful snapshot

[Science guide](README.md) · [Checks](../verification/README.md)

## Encode a local sign in a logical spin

Use the two computational words of L zeros and L ones at each address as a logical basis. Their equal superposition is a Greenberger–Horne–Zeilinger (GHZ) state. Call the equal and opposite superpositions + and −. Start with + at every address. A common gain g gives the conditional local state

> cos(a) |+⟩ − i wₛ(x) sin(a) |−⟩, &nbsp; a = gLθ.

A flip is a logical minus in this basis. In the product expansion, the amplitude for the set S of flipped addresses is

> cos(a)^(m−d) (−i sin(a))^d ∏ over x in S of wₛ(x), &nbsp; d = size of S.

Under the null the set is empty. A record of *which* site flipped would lose the relative signs. Keep the alternatives coherent and first measure only whether the total is one.

## A single flip is enough

If the answer is yes, the normalized state up to overall phase has amplitudes wₛ(x)/√m on the m single-flip basis vectors. The amplitude draw affects just a common scalar. Measuring in the normalized Walsh basis returns s exactly. Orthogonality also permits the same one-flip method for any square array of orthogonal real sign rows.

Conditional on a, the success probability is m sin²(a) cos(a)^(2m−2). Choose

> g = min(1, 1/(L√(mv))), &nbsp; σ² = Var(a) = min(L²v, 1/m).

With constant probability the absolute value of a lies between σ/2 and σ. On this event sin²(a) ≥ σ²/π² by the chord bound on sine. Also cos²(a) ≥ 1−σ², so the remaining factor cos(a)^(2m−2) is at least (1−1/m)^(m−1) ≥ exp(−1) for m ≥ 2. For m = 1 the remaining factor equals one. A successful event therefore has unconditional probability at least c min(1,n²v/m) for a universal c > 0.

Repeat on fresh probes until success or until the fixed budget expires. Report the null on expiry. A budget of order max(1,m/(n²v)) makes the chance of expiry at most 1/3 under every row. The null is always reported correctly. This matches the [lower bound](array.md) even though the receiver starts over each time.

For a known row one may absorb its signs in the gains and prepare a single GHZ state across all n sensors. At unit gain magnitude a logical minus then has probability (1−exp(−2n²v))/2 by the Gaussian characteristic function. The known-profile comparison follows.

## All odd flip counts work at full gain

No gain calibration is needed if the receiver can resolve a larger sector. Measure odd versus even parity of d, preserving the superposition of all subsets in the selected sector. On odd parity, measure the commuting permutations that translate the addresses by each basic bit vector. Translation by h sends S to S+h without changing its size. Since wₛ(x+h) = wₛ(x) wₛ(h), the product in the amplitude is multiplied by wₛ(h)^d. For odd d this is wₛ(h). The entire odd component is therefore an eigenvector of each translation with its corresponding eigenvalue. This holds after averaging the amplitude as well, in the sense that the conditional state is supported on the common eigenspace.

Each basis translation is an involution. A controlled permutation between two Hadamard gates on a fresh control qubit reads its eigenvalue without disturbing the common eigenspace. The b resulting bits give s. When b = 0 a single possible row is already known. Even components have trivial translation character regardless of s. Accepting those as evidence for the constant row would make errors, including on the null.

For a fixed amplitude the minus counts have binomial weights, so odd probability is (1−cos(2a)^m)/2. Set g = 1. Let R be a sum of m independent fair signs, independent of θ. Its characteristic function gives

> E cos(2Lθ)^m = E exp(−2 L² v R²).

Expanding moments gives E R² = m and E R⁴ = 3m²−2m. At least m/2 of the second moment comes from R² ≥ m/2. By Cauchy–Schwarz the probability of that event is at least (m/2)² divided by the fourth moment, hence at least 1/12. Thus

> P(odd) ≥ (1−exp(−m L²v))/24.

This also attains the required order, without knowing v to set the measurement. A promised lower bound on v suffices to budget the repetitions for this receiver. With no positive lower bound, a finite uniform budget is impossible by the converse.

## Limits of the comparison

The cost counts independent field realizations. It does not charge for preparing entangled states, holding a coherent record of flip locations or implementing the permutations. The argument uses the Gaussian law to control the average unitary and the full-gain parity probability. A deterministic amplitude or access to multiple sequential interactions within the same draw changes the experiment.
