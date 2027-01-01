# Locating a fluctuating spatial mode

How many snapshots does it take to find a fixed pattern of signs when the field draws a fresh random amplitude in each snapshot?

Among m Walsh profiles on n equally grouped sensors, detecting and locating a Gaussian field of variance v takes order max(1, m/(n²v)) snapshots. One logical flip can identify the entire profile. Coherent feedback cannot improve the order.

1. [The array and a lower bound with memory](array.md) — how a random amplitude limits coherent control
2. [Reading the profile in a single successful snapshot](receiver.md) — why the flip parity carries a complete spatial label

There are m addresses, a power of two, with n/m qubits each. All sensors experience one parallel interaction per snapshot. The null is the identity. We count snapshots at worst-case success at least 2/3, allowing unrestricted noiseless preparation, memory and joint readout. The variance is positive and known for budgeting.

[Overview](../README.md) · [Related work](../references/README.md) · [Checks](../verification/README.md)
