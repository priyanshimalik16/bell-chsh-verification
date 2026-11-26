# Bell State & CHSH Verification

Computational verification of quantum entanglement using Qiskit — companion project to a review paper on Bell's theorem.

## What this does

Builds all four Bell states and proves they're entangled by computing the reduced density matrix of one qubit (tracing out the other) and showing it's mixed, not pure — a purity of 0.5 and entropy of 1 bit means maximal entanglement.

## Setup

python -m pip install -r requirements.txt

## Run Bell state Verification

python bell_verification.py

Expected output: all four Bell states (Phi+, Phi-, Psi+, Psi-) show purity 0.5000 and entropy 1.0000 bits, confirming maximal entanglement.

## Run CHSH Simulation

python CHSH.py

Simulated measurements at the four CHSH angles (0°, 45°, 22.5°, 67.5°) using Qiskit's AerSimulator with 10,00 shots per correlation. Result:

S = 2.8373 (averaged across runs, consistent with the theoretical maximum)

- Classical limit: 2
- Quantum limit (Tsirelson bound): 2.828 (2√2)

The simulated CHSH value clears the classical bound decisively and lands within statistical noise of the Tsirelson bound, confirming quantum correlations that no local hidden variable theory can reproduce

## Next steps

- Running the same circuit on real IBM Quantum hardware
