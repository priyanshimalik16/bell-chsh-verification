from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

simulator = AerSimulator()
qc_test = QuantumCircuit(2,2)
qc_test.h(0)
qc_test.cx(0,1)
qc_test.measure([0,1],[0,1])
print(qc_test)
job = simulator.run(qc_test,shots=1000)
result = job.result()
counts = result.get_counts()
print(counts)
import numpy as np
def bell_circuit_with_angles(angle_a,angle_b):
    qc = QuantumCircuit(2,2)
    qc.h(0)
    qc.cx(0,1)
    qc.ry(-2*angle_a,0)
    qc.ry(-2*angle_b,1)
    qc.measure([0,1],[0,1])
    return qc
def correlation(angle_a,angle_b,shots=1000):
    qc = bell_circuit_with_angles(angle_a,angle_b)
    job = simulator.run(qc,shots=shots)
    result = job.result()
    counts = result.get_counts()
    total = sum(counts.values())
    same = counts.get('00',0) + counts.get('11',0)
    different = counts.get('01',0) + counts.get('10',0)
    E = (same-different)/total
    return E
print('E(0,0)=',correlation(0,0))
a = 0
a_prime = np.pi/4
b = np.pi/8
b_prime = 3*np.pi/8
E_ab = correlation(a,b,shots=10000)
E_ab_prime = correlation(a,b_prime,shots=10000)
E_a_prime_b = correlation(a_prime,b,shots=10000)
E_a_prime_b_prime = correlation(a_prime,b_prime,shots=10000)
S = E_ab - E_ab_prime + E_a_prime_b + E_a_prime_b_prime
print("E(a,b)=",E_ab)
print("E(a,b')=",E_ab_prime)
print("E(a',b')=",E_a_prime_b_prime)
print("S=",S)
print("Classical limit: 2")
print("Quantum limit(Tsirelson bound):",2*np.sqrt(2))