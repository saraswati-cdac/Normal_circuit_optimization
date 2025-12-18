from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

# Your options (currently unused directly)
options = { 
    "rotation_error": {'rx':[2.000, 3.000], 'ry':[4.000, 4.000], 'rz':[2.000, 5.000]},
    "tsp_model_error": [1.0, 0.0],
    "thermal_factor": 1.0,
    "decoherence_factor": 1.0,
    "depolarization_factor": 1.0,
    "bell_depolarization_factor": 1.0,
    "decay_factor": 1.0,
}

# Create simple circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.x(0)
qc.h(0)
qc.h(1)
qc.x(1)
qc.h(1)
# qc.measure_all()

print("Original depth:", qc.depth())
print("\nOriginal circuit:")
print(qc)

# --- Define a noise model ---
noise_model = NoiseModel()
# Example: add depolarizing error on single and two-qubit gates
single_qubit_error = depolarizing_error(0.02, 1)
two_qubit_error = depolarizing_error(0.05, 2)

# Add errors to noise model
noise_model.add_all_qubit_quantum_error(single_qubit_error, ['h', 'rx', 'ry', 'rz'])
noise_model.add_all_qubit_quantum_error(two_qubit_error, ['cx'])

# Check if noise is active
if len(noise_model.to_dict()["errors"]) > 0:
    print("\n _Noise model is ACTIVE")
    print(f"Total errors defined: {len(noise_model.to_dict()['errors'])}")
    for i, e in enumerate(noise_model.to_dict()['errors']):
        print(f"  Error {i+1}: {e['operations']} -> Type: {e['type']}")
else:
    print("\n❌ No noise introduced")

# --- Use noisy simulator ---
backend = AerSimulator(noise_model=noise_model)

# Transpile (logical optimization only)
optimized_qc = transpile(qc, backend=backend, optimization_level=3)

print("\nOptimized depth:", optimized_qc.depth())
print("\nOptimized circuit:\n", optimized_qc)
