# Finite checks

[Scientific account](../science/README.md) · [Source](check.py)

Use Python 3.10 or newer and its standard library. From the repository root, run

> `python3 verification/check.py`

Expected output

> `Walsh rows, translations, response budget and parity verified`  
> `Four sites at flip probability 1/4: one 27/64, odd 15/32`

The script checks every subset and translation through eight addresses, the generator identity at local spin sums for two sensors per address, and finite parity probabilities. The assertions cover the examples in the code. See the linked proofs for the general statements and limits.
