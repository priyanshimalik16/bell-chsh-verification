# Bell State & CHSH Verification

Computational verification of quantum entanglement using Qiskit — companion project to a review paper on Bell's theorem.

## What this does

Builds all four Bell states and proves they're entangled by computing the reduced density matrix of one qubit (tracing out the other) and showing it's mixed, not pure — a purity of 0.5 and entropy of 1 bit means maximal entanglement.

## Setup

python -m pip install -r requirements.txt

## Run

python bell_verification.py

Expected output: all four Bell states (Phi+, Phi-, Psi+, Psi-) show purity 0.5000 and entropy 1.0000 bits, confirming maximal entanglement.

## Next steps

- CHSH inequality simulation (checking correlation values approach the Tsirelson bound of 2 times sqrt(2))
- Running the same circuit on real IBM Quantum hardware