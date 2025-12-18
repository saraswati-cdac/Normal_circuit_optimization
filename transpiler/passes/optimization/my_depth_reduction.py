"""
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
qc.cx(0, 2)
qc.t(1)
qc.h(2)

print("Original circuit:")
print(qc.draw())

# Show gate counts before optimization
print("\nGate counts before reduction:", qc.count_ops())

# Run transpilation with optimization
optimized = transpile(qc, backend=backend, optimization_level=3)

print("\nOptimized circuit:")
print(optimized.draw())

# Show gate counts after optimization
print("\nGate counts after reduction:", optimized.count_ops())
"""
from qiskit.transpiler.basepasses import TransformationPass

class MyDepthReduction(TransformationPass):
    """Custom pass to reduce circuit depth by canceling redundant H gates."""

    def run(self, dag):
        print("Runnnig depth reduction function")
        for node in list(dag.op_nodes()):
            if node.name == "h":
                successors = list(dag.successors(node))
                if len(successors) == 1 and successors[0].name == "h":
                    # Cancel H–H pairs
                    dag.remove_op_node(successors[0])
                    dag.remove_op_node(node)
        return dag
