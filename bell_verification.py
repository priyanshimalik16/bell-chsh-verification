from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector,DensityMatrix,partial_trace,entropy
import numpy as np

def build_bell_circuit(state_name):
    qc = QuantumCircuit(2)
    if state_name =='Phi+':
        pass
    elif state_name == 'Phi-':
        qc.x(0)
    elif state_name == 'Psi+':
        qc.x(1)
    elif state_name == 'Psi-':
        qc.x(0)
        qc.x(1)
    qc.h(0)
    qc.cx(0,1)
    return qc

def verify_entanglement(qc,state_name):
    sv = Statevector.from_instruction(qc)
    full_dm = DensityMatrix(sv)
    reduced_dm = partial_trace(full_dm,[1])
    purity = np.real(np.trace(reduced_dm.data @ reduced_dm.data))
    vn_entropy = entropy(reduced_dm,base=2)
    print(f'|{state_name}> purity:{purity:.4f} entropy: {vn_entropy:.4f} bits')
    return purity,vn_entropy
for name in ['Phi+','Phi-','Psi+','Psi-']:
    circuit = build_bell_circuit(name)
    verify_entanglement(circuit,name)