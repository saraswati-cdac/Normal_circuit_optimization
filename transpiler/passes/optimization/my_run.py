

from qiskit import QuantumCircuit
from qiskit.transpiler import PassManager
from qiskit.transpiler.passes.optimization.my_depth_reduction import MyDepthReduction  # import your pass

# Build a test circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.h(0)
qc.h(0)
qc.measure_all()

print("Original depth:", qc.depth())

# Run with custom PassManager
pm = PassManager([MyDepthReduction()])
optimized_qc = pm.run(qc)

print("Optimized depth:", optimized_qc.depth())

print("\nOriginal circuit:")
print(qc)
print("Optimized depth:", optimized_qc.depth())
print("\nOptimized circuit:")
print(optimized_qc)



# from qiskit import QuantumCircuit, transpile


# qc = QuantumCircuit(2)

# qc.h(0)
# qc.h(0)
# qc.h(0)
# qc.h(1)
# qc.h(1)
# qc.h(1)
# #qc.measure_all()

# print("Original depth:", qc.depth())
# print("\nOptimized circuit:")
# print(qc)

# optimized_qc = transpile(qc, optimization_level=2)

# print("Optimized depth:", optimized_qc.depth())
# print("\nOptimized circuit:\n", optimized_qc)
