# grader.py
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np

def create_circuit(qc: QuantumCircuit):
    circuit_correct = QuantumCircuit(1)
    circuit_correct.h(0)
    circuit_correct.x(0)
    circuit_correct.h(0)

    if qc == circuit_correct:
        print("正解です！")
    else:
        print("不正解です...")

def create_circuit_from_circle(qc: QuantumCircuit):
    circuit_correct = QuantumCircuit(1)
    circuit_correct.x(0)

    if qc == circuit_correct:
        print("正解です！")
    else:
        print("不正解です...")

def grade_2qubit1(qc: QuantumCircuit):
    circuit_correct = QuantumCircuit(2)
    circuit_correct.h(0)
    circuit_correct.h(1)

    if qc == circuit_correct:
        print("正解です！")
    else:
        print("不正解です...")

def grade_equal_superposition_amplitude(qc: QuantumCircuit):
    """
    学生が作った1量子ビット回路 qc が、
    |ψ> = (|0> + |1>)/√2 となるかどうかを判定する。
    シミュレーション（サンプリング）は行わない。

    Parameters
    ----------
    qc : QuantumCircuit
        学生の作った量子回路（1量子ビット）
    tolerance : float, optional
        振幅の誤差許容範囲

    Returns
    -------
    正解！or 失敗...
    """

    # チェック：1量子ビットであること
    if qc.num_qubits != 1:
        return f"今回は1量子ビットのみですが{qc.num_qubits}ビットが入力されています．"

    # 理論的に状態ベクトルを計算
    psi = Statevector.from_instruction(qc)
    amplitudes = psi.data  # array([a0, a1])

    # 期待される確率振幅
    circuit_correct = QuantumCircuit(1)
    circuit_correct.h(0)
    psi_correct = Statevector.from_instruction(circuit_correct)
    amplitudes_correct = psi_correct.data  # array([a0, a1])


    # 確率振幅を比較
    if np.abs(amplitudes[0])**2==np.abs(amplitudes_correct[0])**2 and np.abs(amplitudes[1])**2==np.abs(amplitudes_correct[1])**2:
        print("正解です！他にも解答はあります！いろんなゲートを作用させてみよう！")
    else:
        print("不正解です...")

def grade_equal_superposition_amplitude2(qc: QuantumCircuit):
    """
    学生が作った1量子ビット回路 qc が、
    |ψ> = (|0> + |1>)/√2 となるかどうかを判定する。
    シミュレーション（サンプリング）は行わない。

    Parameters
    ----------
    qc : QuantumCircuit
        学生の作った量子回路（1量子ビット）
    tolerance : float, optional
        振幅の誤差許容範囲

    Returns
    -------
    正解！or 失敗...
    """

    # チェック：1量子ビットであること
    if qc.num_qubits != 2:
        return f"今回は1量子ビットのみですが{qc.num_qubits}ビットが入力されています．"

    # 理論的に状態ベクトルを計算
    psi = Statevector.from_instruction(qc)
    amplitudes = psi.data  # array([a0, a1, a2, a3])

    # 期待される確率振幅
    circuit_correct = QuantumCircuit(2)
    circuit_correct.h(0)
    circuit_correct.h(1)
    psi_correct = Statevector.from_instruction(circuit_correct)
    amplitudes_correct = psi_correct.data # array([a0, a1, a2, a3])


    # 確率振幅を比較
    if np.abs(amplitudes[0])**2==np.abs(amplitudes_correct[0])**2 and np.abs(amplitudes[1])**2==np.abs(amplitudes_correct[1])**2 and np.abs(amplitudes[2])**2==np.abs(amplitudes_correct[2])**2 and np.abs(amplitudes[3])**2==np.abs(amplitudes_correct[3])**2 :
        print("正解です！他にも解答はあります！いろんなゲートを作用させてみよう！")
    else:
        print("不正解です...")

def grade_bell(qc: QuantumCircuit):
    psi = Statevector.from_instruction(qc)
    amplitudes = psi.data  # array([a0, a1, a2, a3])

    circuit_correct = QuantumCircuit(2)
    circuit_correct.h(0)
    circuit_correct.cx(0, 1)
    psi_correct = Statevector.from_instruction(circuit_correct)
    amplitudes_correct = psi_correct.data 

    if amplitudes[0]==amplitudes_correct[0] and amplitudes[1]==amplitudes_correct[1] and amplitudes[2]==amplitudes_correct[2] and amplitudes[3]==amplitudes_correct[3]:
        print("正解です！")
    else:
        print("不正解です...")

def grade_sum1(qc: QuantumCircuit):
    """
    学生が作った1量子ビット回路 qc が、
    |ψ> = (|0> + |1>)/√2 となるかどうかを判定する。
    シミュレーション（サンプリング）は行わない。

    Parameters
    ----------
    qc : QuantumCircuit
        学生の作った量子回路（1量子ビット）
    tolerance : float, optional
        振幅の誤差許容範囲

    Returns
    -------
    正解！or 失敗...
    """

    # チェック：1量子ビットであること
    if qc.num_qubits != 2:
        return f"今回は1量子ビットのみですが{qc.num_qubits}ビットが入力されています．"

    # 理論的に状態ベクトルを計算
    psi = Statevector.from_instruction(qc)
    amplitudes = psi.data  # array([a0, a1, a2, a3])

    # 期待される確率振幅
    circuit_correct = QuantumCircuit(2)
    circuit_correct.x(1)
    circuit_correct.cx(0, 1)
    psi_correct = Statevector.from_instruction(circuit_correct)
    amplitudes_correct = psi_correct.data # array([a0, a1, a2, a3])


    # 確率振幅を比較
    if np.abs(amplitudes[0])**2==np.abs(amplitudes_correct[0])**2 and np.abs(amplitudes[1])**2==np.abs(amplitudes_correct[1])**2 and np.abs(amplitudes[2])**2==np.abs(amplitudes_correct[2])**2 and np.abs(amplitudes[3])**2==np.abs(amplitudes_correct[3])**2 :
        print("正解です！")
    else:
        print("不正解です...")

def grade_sum2(qc: QuantumCircuit):
    circuit_correct = QuantumCircuit(2)
    circuit_correct.h(0)
    circuit_correct.h(1)
    circuit_correct.cx(0, 1)
    if qc == circuit_correct:
        print("正解です！")
    else:
        print("不正解です...")