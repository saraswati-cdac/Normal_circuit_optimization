from qiskit import QuantumCircuit, transpile
try:
    # Option 1: Fake hardware backend (requires qiskit-ibm-runtime)
    from qiskit_ibm_runtime.fake_provider import FakeManilaV2
    backend = FakeManilaV2()
except ImportError:
    # Option 2: Use Aer simulator if fake backend not available
    from qiskit_aer import AerSimulator
    backend = AerSimulator()

# Example circuit
qc = QuantumCircuit(3)
qc.h(0)
qc.cx(0, 1)
qc.cx(1, 2)

print("Original circuit:")
print(qc.draw())

# Run transpilation
optimized = transpile(qc, backend=backend, optimization_level=3)
print("\nOptimized circuit:")
print(optimized.draw())
