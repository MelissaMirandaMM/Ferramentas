from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def main():
    # 1. Inicialização (2 qubits, 2 bits clássicos para leitura)
    qc = QuantumCircuit(2, 2)

    # 2. Geração de Incerteza e Emaranhamento
    qc.h(0)         # Porta Hadamard no qubit 0
    qc.cx(0, 1)     # Porta CNOT (qubit 0 controla o 1)

    # Medição (colapso do estado)
    qc.measure([0, 1], [0, 1])

    print("--- Desenho do Circuito IBM ---")
    print(qc.draw())

    # 3. Simulação (Executando 1000 vezes)
    simulator = Aer.get_backend('qasm_simulator')
    compiled_circuit = transpile(qc, simulator)
    job = simulator.run(compiled_circuit, shots=1000)
    result = job.result()
    counts = result.get_counts(qc)

    # 4. Plotagem do Histograma
    plot_histogram(counts, title="IBM Qiskit: Distribuição de Probabilidades")
    plt.show()


if __name__ == '__main__':
    main()
