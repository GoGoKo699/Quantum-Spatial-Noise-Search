# Thirty milestones

[Overview](../README.md) · [Source and bridge](bridge.md) · [Scientific account](../science/README.md)

The first 9 questions build the model needed to understand the result. The remaining 21 follow its proof and implications, from how a random amplitude limits coherent control to why the flip parity carries a complete spatial label. Each step uses the preceding one unless a different dependency is listed.

## Background · [Source and worked example](bridge.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M01 | Start | What is shared across the array? | All addresses see the same random amplitude up to a fixed pattern of signs. |
| M02 | M01 | What changes between snapshots? | The amplitude is independently redrawn while the row label remains fixed. |
| M03 | M02 | What makes two rows orthogonal? | A differing label bit pairs every positive product with a negative one. |
| M04 | M03 | Why exclude a global sign reversal? | The centered Gaussian gives opposite patterns identical data laws. |
| M05 | M04 | What is the null experiment? | All control is available but the interaction is the identity. |
| M06 | M05 | How does the textbook measure distinguishability? | Half the trace norm controls optimal binary success. |
| M07 | M06 | What overlap can give success two thirds? | Two pure states must have squared overlap at most eight ninths. |
| M08 | M07 | Why give access to purifications in a lower bound? | Discarding registers is always allowed, so better access only helps. |
| M09 | M08 | How does a search imply many tests? | The null answer must separate the null from every possible row. |

## Results · [The array and a lower bound with memory](../science/array.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M10 | M09 | What is the response at one address? | A weighted sum of L Pauli operators has norm at most L. |
| M11 | M10 | What can the controller do between draws? | It may retain quantum memory and perform conditional operations. |
| M12 | M11 | How can feedback be represented coherently? | Store each outcome and let future common isometries act on the record. |
| M13 | M12 | Where is the Gaussian amplitude in a purification? | A fresh environment carries the random unitary as a function of its draw. |
| M14 | M13 | What happens on projection onto the null environment? | Each alternative is contracted by the Gaussian average of its unitary. |
| M15 | M14 | Why is this average positive? | Each generator eigenvalue produces an exponential of a nonpositive real number. |
| M16 | M15 | What limits the change in overlap? | Weighted Cauchy–Schwarz links a null response to the loss of projected norm. |
| M17 | M16 | Why do many snapshots cost only a sum of responses? | The norm losses telescope to at most one. |
| M18 | M17 | How do the rows share a single budget? | Column orthogonality collapses the sum of generator squares to local squares. |
| M19 | M18 | How does the minimax requirement enter? | Every row consumes a constant amount of the summed overlap budget. |

## Results · [Reading the profile in a single successful snapshot](../science/receiver.md)

| ID | Uses | Question | Understanding target and connection |
| --- | --- | --- | --- |
| M20 | M19 | How does local entanglement amplify a phase? | The two logical words have generator eigenvalues separated by twice L. |
| M21 | M20 | Which measurement would erase the label? | Reporting a flipped site discards the relative signs. |
| M22 | M21 | What does one coherent flip encode? | After conditioning, the amplitudes are a normalized Walsh row. |
| M23 | M22 | How is attenuation selected? | Cap the logical phase variance at one over m. |
| M24 | M23 | Why is a typical amplitude enough? | On a fixed Gaussian event the single-flip probability is proportional to m times the phase variance. |
| M25 | M24 | How does the null decision work? | Expiry after independent unsuccessful attempts reports the null. |
| M26 | M25 | Why does knowing the row help? | A single global GHZ state can absorb all prescribed signs. |
| M27 | M26 | Which symmetry reads out every odd count? | Each translation eigenvalue is the corresponding Walsh sign. |
| M28 | M27 | Why is parity needed first? | Even translations always have the constant character and would produce a false identification. |
| M29 | M28 | How does full-gain success stay bounded? | A sum of fair signs converts the averaged parity into a fourth-moment estimate. |
| M30 | M29 | What resource is excluded from this comparison? | Snapshot count leaves the time and cost of joint readout unspecified. |
