# From the background to the result

[Milestones](README.md) · [Scientific account](../science/README.md)

## Starting point

John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). The author’s 2018 prepublication draft, section 3.1 and Theorem 3.4, develops state discrimination by trace distance. This gives the last step of the lower bound once the adaptive experiment has been purified.

## From binary decisions to a search

For equally likely states P and Q, Theorem 3.4 gives optimal success (1 + D)/2, where D is half the trace norm of P−Q. If both states are pure with overlap F, then D = √(1−|F|²). A procedure with success at least 2/3 on each hypothesis needs D ≥ 1/3. Giving the receiver extra registers to purify the two states can only improve discrimination because it can ignore them.

In a search, compare the null against **each** possible field. Every comparison uses the same null state. The [proof](../science/array.md) exploits this by summing the permitted response of the null over all rows.

## Four addresses

Order addresses as 00, 01, 10 and 11. For s = 10 the signs are +,+,−,−. At a fixed angle with sin²(a) = 1/4 the chance of exactly one flip is

> 4 × (1/4) × (3/4)³ = 27/64.

Inside this sector the normalized vector is (1, 1, −1, −1)/2 up to a common phase. Its inner product with the constant vector (1, 1, 1, 1)/2 is zero. The other two incorrect Walsh rows are also orthogonal. Thus a single successful event reads both label bits. Measuring a site instead gives each address probability 1/4, independent of the row.

At the same angle three flips contribute 3/64. All odd counts together give 15/32. The [translation measurement](../science/receiver.md) retains both sectors and leads to a bound uniform in the phase variance.
