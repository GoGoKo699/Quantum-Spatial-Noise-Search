# Locating a fluctuating spatial mode

How many snapshots does it take to find a fixed pattern of signs when the field draws a fresh random amplitude in each snapshot?

**Among m Walsh profiles on n equally grouped sensors, detecting and locating a Gaussian field of variance v takes order max(1, m/(n²v)) snapshots. One logical flip can identify the entire profile. Coherent feedback cannot improve the order.**

| Regime | Result |
| --- | --- |
| Known profile, detection alone | Order max(1, 1/(n²v)) snapshots. |
| Unknown profile, detection alone | Order max(1, m/(n²v)) snapshots. |
| Detection and identification | The same order. One readout uses a calibrated gain. An odd-parity readout works at full gain. |

There are m addresses, a power of two, with n/m qubits each. All sensors experience one parallel interaction per snapshot. The null is the identity. We count snapshots at worst-case success at least 2/3, allowing unrestricted noiseless preparation, memory and joint readout. The variance is positive and known for budgeting.

## Reading routes

- [Scientific account](science/README.md) · [The array and a lower bound with memory](science/array.md) · [Reading the profile in a single successful snapshot](science/receiver.md)
- [Thirty milestones](learning/README.md) · [Background and worked example](learning/bridge.md)
- [Related work](references/README.md) · [Structured bibliography](references/works.json)
- [Verification](verification/README.md) · [Reader guide](llms.txt)

## Reproduce the finite checks

Run `python3 verification/check.py` from the repository root. Python 3.10 or newer and its standard library are sufficient. The script checks every subset and translation through eight addresses, the generator identity at local spin sums for two sensors per address, and finite parity probabilities.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
