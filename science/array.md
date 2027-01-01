# The array and a lower bound with memory

[Science guide](README.md) · [Next](receiver.md)

## What a snapshot supplies

Set m = 2^b, with b a nonnegative integer. Label the addresses x and profiles s by b-bit strings. Let wₛ(x) equal +1 when the bitwise inner product is even and −1 when it is odd. Bit-string addition below is exclusive OR. Two different rows have zero inner product. Indeed flipping one bit on which their labels differ pairs each term of their inner product with its negative. Each row has squared norm m, and the columns obey the same identity.

At each x there are L sensors, for a total n = mL. The promise is either no field or one fixed row s. In a signal snapshot the local field is θ wₛ(x), with θ a single real Gaussian of mean zero and variance v > 0. The amplitude is hidden and independently redrawn for each snapshot. The sign pattern is fixed. Its negative has the same distribution and is excluded by choosing rows with wₛ(0) = 1.

Each qubit interacts once in parallel. With Pauli Z eigenvalues ±1 our convention is

> Uₛ(θ) = exp(−i θ Gₛ), &nbsp; Gₛ = Σₓ wₛ(x) Bₓ, &nbsp; Bₓ = Σⱼ gₓⱼ Zₓⱼ.

The real gains have absolute value at most one. They are chosen before the snapshot. One can also let a coherent control register select among gain lists, using the corresponding block diagonal Bₓ. In all cases the operator norm of Bₓ is at most L. Under the null the evolution is the identity. There is no other noise, no access to the amplitude and no additional control inside an interaction.

Between snapshots the receiver may entangle all probes with arbitrary memory, keep past quantum states, use feedback or reset. Include the entire record in memory. Cost T is a worst-case budget of snapshots. A stopped protocol can pad with zero gains. The task is to report the null or the correct row with probability at least 2/3 for every hypothesis. The weaker detection task merges all row labels into one signal answer.

## Claim

Even detection requires at least c max(1, m/(n²v)) snapshots for an absolute c > 0. The [receivers](receiver.md) attain this order for full identification with fresh, independent probes and no feedback. The price relative to knowing the row comes from sharing a finite response across the possible directions.

## Projecting an alternative onto the null environment

Keep all discarded systems, purify the initial state and implement the interleaved controls as common isometries. Deferred measurement allows the same description for classical feedback with a stored record. The resulting states under the null follow a fixed sequence of unit vectors uₜ immediately before shot t. Under a signal the independent Gaussian draws can each be represented by a fresh environment. Concretely, in the space of square-integrable functions of θ with Gaussian probability measure, the null appends the constant function 1. The alternative sends a vector z to the function θ ↦ Uₛ(θ) z. This is an isometry and discarding the environment gives the required random-unitary channel.

Project all earlier environment factors of the alternative purification onto the constant functions. Call the resulting vector just before shot t, without normalization, zₛ,ₜ. It starts equal to u₁. Future controls never act on the hidden draws. Hence each projected alternative step applies

> Aₛ,ₜ = E Uₛ(θ) = exp(−v Gₛ,ₜ²/2)

followed by the same isometry as the null. The Gaussian identity follows on each eigenvalue. This is the average of the unitary on one branch of a purification. The receiver’s density matrix is obtained by averaging conjugations, a different operation. Projecting is a device for computing the global overlap.

## Bounding the overlap loss

In one step write A, u, z for these quantities. Because the isometry preserves inner products, the change of overlap has magnitude equal to that of ⟨u,(I−A)z⟩. Since 0 ≤ A ≤ I, Cauchy–Schwarz with the positive operator I−A gives

> |⟨u,(I−A)z⟩|² ≤ ⟨u,(I−A)u⟩ ⟨z,(I−A²)z⟩.

Here I−A ≤ I−A². The second factor is exactly the decrease in the projected alternative’s squared norm. These decreases sum to at most one. Summing the overlap changes from initial overlap one, then using Cauchy–Schwarz across time, gives for the final purification overlap Fₛ

> |1−Fₛ|² ≤ Σₜ ⟨uₜ,(I−Aₛ,ₜ)uₜ⟩ ≤ (v/2) Σₜ ⟨uₜ,Gₛ,ₜ² uₜ⟩.

The last inequality uses 1−exp(−y) ≤ y for y ≥ 0. All expectations on the right are along a single null trajectory, even when feedback differs strongly on the signal branches.

## Accounting for every row

At each time, column orthogonality gives the operator identity and bound

> Σₛ Gₛ,ₜ² = m Σₓ Bₓ,ₜ² ≤ m² L² I = n² I.

It applies also to gains controlled by quantum memory. Summing the preceding inequality over rows therefore gives at most T v n²/2.

A successful decision makes the probability of the null answer differ by at least 1/3 between the null and every alternative. Even given the purifications, this difference cannot exceed √(1−|Fₛ|²), the trace distance of their pure states. One can check this by diagonalizing the difference of the two projectors in their span. Thus each row contributes at least (1−√(8/9))² to the sum of squared overlap losses. We conclude

> T ≥ 2 (1−√(8/9))² m/(v n²).

Zero shots cannot discriminate, proving the other part of the bound. If the row is known, keep only that row and use the operator norm bound n instead. This gives the corresponding lower bound with m replaced by one.
