from definitions import *
from clifford_error_enumeration_definitions import (
    apply_mqpm_error,
    apply_storage_errors,
    faulty_mqpm,
)

def apply_iceberg_x_mqpm_errors(state, n, p, count, target):
    # totalerrors = n + (2/n) - 1
    (state, p) = apply_mqpm_error(state, n, p, "XX" + "I" * (n - 2), 4 + 2/3, count, target)
    (state, p) = apply_mqpm_error(state, n, p, "I" * (n - 2) + "XX", 4 + 2/3, count, target + 1)
    for i in range(n):
            errorstring = ["I"] * n
            errorstring[i] = "X"
            (state, p) = apply_mqpm_error(state, n, p, "".join(errorstring), 1/3, count, target + i)
    for i in range(0, n//2 - 3):
        break_after_qubits = (i + 1) * 2
        errorstring = ["X"] * break_after_qubits + ["I"] * (n-break_after_qubits)
        (state, p) = apply_mqpm_error(state, n, p, "".join(errorstring), 3 + 2/3, count, target + n + i)
    for i in range(0, n//2 - 2):
        errorstring = ["I"] * n
        errorstring[i * 2] = "X"
        errorstring[i * 2 + 1] = "X"
        (state, p) = apply_mqpm_error(state, n, p, "".join(errorstring), 2/3, count, target + n + i)

def apply_iceberg_z_mqpm_errors(state, n, p, count, target):
    # totalerrors = 2n - 3
    (state, p) = apply_mqpm_error(state, n, p, "Z" + "I" * (n - 1), 2 + 1/3, count, target)
    (state, p) = apply_mqpm_error(state, n, p, "I" * (n - 1) + "Z", 2 + 1/3, count, target + 1)
    for i in range(0, n-2):
            qubit = i + 1
            errorstring = ["I"] * n
            errorstring[qubit] = "Z"
            (state, p) = apply_mqpm_error(state, n, p, "".join(errorstring), 1/3, count, target + 2 + i)
    for i in range(0, n - 3):
        break_after_qubits = i + 2
        errorstring = ["Z"] * break_after_qubits + ["I"] * (n-break_after_qubits)
        (state, p) = apply_mqpm_error(state, n, p, "".join(errorstring), 1 + 2/3, count, target + n + i)

    return state, p

def iceberg_4_clifford_error_simulation(count):
    p=0
    n=4

    state = kron(*[id for _ in range(n-2)], zerovector.T, plusvector.T)
    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 0) # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 7, count, 12)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, 4, p, "XIII", 1/3, count, 13)
    (state, p) = apply_mqpm_error(state, 4, p, "IXII", 1/3, count, 14)
    (state, p) = apply_mqpm_error(state, 4, p, "IIXI", 1/3, count, 15)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIX", 1/3, count, 16)
    (state, p) = apply_mqpm_error(state, 4, p, "XXII", 5 + 2/3, count, 17)
    
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 7, count, 18)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, 4, p, "ZIII", 2 + 1/3, count, 19)
    (state, p) = apply_mqpm_error(state, 4, p, "IZII", 1/3, count, 20)
    (state, p) = apply_mqpm_error(state, 4, p, "IIZI", 1/3, count, 21)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIZ", 2 + 1/3, count, 22)
    (state, p) = apply_mqpm_error(state, 4, p, "ZZII", 1 + 2/3, count, 23)

    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 24)  # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 7, count, 36)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, 4, p, "XIII", 1/3, count, 37)
    (state, p) = apply_mqpm_error(state, 4, p, "IXII", 1/3, count, 38)
    (state, p) = apply_mqpm_error(state, 4, p, "IIXI", 1/3, count, 39)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIX", 1/3, count, 40)
    (state, p) = apply_mqpm_error(state, 4, p, "XXII", 5 + 2/3, count, 41)
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 7, count, 42)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, 4, p, "ZIII", 2 + 1/3, count, 43)
    (state, p) = apply_mqpm_error(state, 4, p, "IZII", 1/3, count, 44)
    (state, p) = apply_mqpm_error(state, 4, p, "IIZI", 1/3, count, 45)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIZ", 2 + 1/3, count, 46)
    (state, p) = apply_mqpm_error(state, 4, p, "ZZII", 1 + 2/3, count, 47)


    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 48)  # pyright: ignore[reportGeneralTypeIssues]


    pout = np.trace(np.matmul(state, state.conjugate().T)) / 2**(n-2)
    state = np.matmul(kron(*[id for _ in range(n-2)], zerovector, plusvector), state) * (np.sqrt(2) ** 2)

    pid = np.abs(np.trace(conjugate(kron(*[id]*(n-2), state), duplicate_bell_state(bell, n-2)))) ** 2


    totalperror = 0
    totalpxerror = 0
    totalpyerror = 0
    totalpzerror = 0
    if pout > 1e-5 and pid < pout * 0.99999:
        for stateput_error in itertools.product(["I", "X", "Y", "Z"], repeat=n-2):
            if stateput_error.count("I") == n-2:
                continue
            perror = np.abs(np.trace(conjugate(kron(*[pauli_error_dict[x] for x in stateput_error], state), duplicate_bell_state(bell, n-2)))) ** 2
            if perror > 1e-5:
                totalpxerror += perror * stateput_error.count("X")
                totalpyerror += perror * stateput_error.count("Y")
                totalpzerror += perror * stateput_error.count("Z")
                totalperror += perror

    return pout, totalperror, totalpxerror, totalpyerror, totalpzerror, pid, p


def iceberg_6_clifford_error_simulation(count):
    p=0
    n=4

    state = kron(*[id for _ in range(n-2)], zerovector.T, plusvector.T)
    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 0) # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 7, count, 12)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, 4, p, "XIIIII", 1/3, count, 13)
    (state, p) = apply_mqpm_error(state, 4, p, "IXIIII", 1/3, count, 14)
    (state, p) = apply_mqpm_error(state, 4, p, "IIXIII", 1/3, count, 15)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIXII", 1/3, count, 16)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIIXI", 1/3, count, 16)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIIIX", 1/3, count, 16)
    (state, p) = apply_mqpm_error(state, 4, p, "XXIIII", 5 + 2/3, count, 17)
    (state, p) = apply_mqpm_error(state, 4, p, "IIXXII", 5 + 2/3, count, 17)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIIXX", 5 + 2/3, count, 17)
    
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 7, count, 18)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, 4, p, "ZIIIII", 2 + 1/3, count, 19)
    (state, p) = apply_mqpm_error(state, 4, p, "IZIIII", 1/3, count, 20)
    (state, p) = apply_mqpm_error(state, 4, p, "IIZIII", 1/3, count, 21)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIZII", 2 + 1/3, count, 22)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIIZI", 2 + 1/3, count, 22)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIIIZ", 2 + 1/3, count, 22)
    (state, p) = apply_mqpm_error(state, 4, p, "ZZIIII", 1 + 2/3, count, 23)

    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 24)  # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 7, count, 36)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, 4, p, "XIII", 1/3, count, 37)
    (state, p) = apply_mqpm_error(state, 4, p, "IXII", 1/3, count, 38)
    (state, p) = apply_mqpm_error(state, 4, p, "IIXI", 1/3, count, 39)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIX", 1/3, count, 40)
    (state, p) = apply_mqpm_error(state, 4, p, "XXII", 5 + 2/3, count, 41)
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 7, count, 42)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, 4, p, "ZIII", 2 + 1/3, count, 43)
    (state, p) = apply_mqpm_error(state, 4, p, "IZII", 1/3, count, 44)
    (state, p) = apply_mqpm_error(state, 4, p, "IIZI", 1/3, count, 45)
    (state, p) = apply_mqpm_error(state, 4, p, "IIIZ", 2 + 1/3, count, 46)
    (state, p) = apply_mqpm_error(state, 4, p, "ZZII", 1 + 2/3, count, 47)


    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 48)  # pyright: ignore[reportGeneralTypeIssues]


    pout = np.trace(np.matmul(state, state.conjugate().T)) / 2**(n-2)
    state = np.matmul(kron(*[id for _ in range(n-2)], zerovector, plusvector), state) * (np.sqrt(2) ** 2)

    pid = np.abs(np.trace(conjugate(kron(*[id]*(n-2), state), duplicate_bell_state(bell, n-2)))) ** 2


    totalperror = 0
    totalpxerror = 0
    totalpyerror = 0
    totalpzerror = 0
    if pout > 1e-5 and pid < pout * 0.99999:
        for stateput_error in itertools.product(["I", "X", "Y", "Z"], repeat=n-2):
            if stateput_error.count("I") == n-2:
                continue
            perror = np.abs(np.trace(conjugate(kron(*[pauli_error_dict[x] for x in stateput_error], state), duplicate_bell_state(bell, n-2)))) ** 2
            if perror > 1e-5:
                totalpxerror += perror * stateput_error.count("X")
                totalpyerror += perror * stateput_error.count("Y")
                totalpzerror += perror * stateput_error.count("Z")
                totalperror += perror

    return pout, totalperror, totalpxerror, totalpyerror, totalpzerror, pid, p





all_runs_preject = 0
all_runs_pout = 0
all_runs_perror = 0
all_runs_pxerror = 0
all_runs_pyerror = 0
all_runs_pzerror = 0
all_runs_pid = 0

for counter in range(65):
    pout, perror, pxerror, pyerror, pzerror, pid, p = iceberg_4_clifford_error_simulation(counter)

    all_runs_preject += (1-pout) * p
    all_runs_pout += pout * p
    all_runs_perror += perror * p
    all_runs_pxerror += pxerror * p
    all_runs_pyerror += pyerror * p
    all_runs_pzerror += pzerror * p
    all_runs_pid += pid * p

print(all_runs_preject, all_runs_perror, all_runs_pxerror, all_runs_pyerror, all_runs_pzerror, all_runs_pid, all_runs_pout)