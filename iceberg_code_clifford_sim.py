from definitions import *
from clifford_error_enumeration_definitions import (
    apply_mqpm_error,
    apply_storage_errors,
    faulty_mqpm,
)

def iceberg_4_clifford_error_simulation(count):
    p=0
    n=4

    state = kron(*[id for _ in range(n-2)], zerovector.T, plusvector.T)
    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 0) # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 7, count, 12)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, n, p, "XIII", 1/3, count, 13)
    (state, p) = apply_mqpm_error(state, n, p, "IXII", 1/3, count, 14)
    (state, p) = apply_mqpm_error(state, n, p, "IIXI", 1/3, count, 15)
    (state, p) = apply_mqpm_error(state, n, p, "IIIX", 1/3, count, 16)
    (state, p) = apply_mqpm_error(state, n, p, "XXII", 5 + 2/3, count, 17)
    
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 7, count, 18)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, n, p, "ZIII", 2 + 1/3, count, 19)
    (state, p) = apply_mqpm_error(state, n, p, "IZII", 1/3, count, 20)
    (state, p) = apply_mqpm_error(state, n, p, "IIZI", 1/3, count, 21)
    (state, p) = apply_mqpm_error(state, n, p, "IIIZ", 2 + 1/3, count, 22)
    (state, p) = apply_mqpm_error(state, n, p, "ZZII", 1 + 2/3, count, 23)

    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 24)  # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 7, count, 36)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, n, p, "XIII", 1/3, count, 37)
    (state, p) = apply_mqpm_error(state, n, p, "IXII", 1/3, count, 38)
    (state, p) = apply_mqpm_error(state, n, p, "IIXI", 1/3, count, 39)
    (state, p) = apply_mqpm_error(state, n, p, "IIIX", 1/3, count, 40)
    (state, p) = apply_mqpm_error(state, n, p, "XXII", 5 + 2/3, count, 41)
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 7, count, 42)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, n, p, "ZIII", 2 + 1/3, count, 43)
    (state, p) = apply_mqpm_error(state, n, p, "IZII", 1/3, count, 44)
    (state, p) = apply_mqpm_error(state, n, p, "IIZI", 1/3, count, 45)
    (state, p) = apply_mqpm_error(state, n, p, "IIIZ", 2 + 1/3, count, 46)
    (state, p) = apply_mqpm_error(state, n, p, "ZZII", 1 + 2/3, count, 47)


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
    n=6

    state = kron(*[id for _ in range(n-2)], zerovector.T, plusvector.T)
    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 0) # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 12, count, 18)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, n, p, "XIIIII", 1/3, count, 19)
    (state, p) = apply_mqpm_error(state, n, p, "IXIIII", 1/3, count, 20)
    (state, p) = apply_mqpm_error(state, n, p, "IIXIII", 1/3, count, 21)
    (state, p) = apply_mqpm_error(state, n, p, "IIIXII", 1/3, count, 22)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIXI", 1/3, count, 23)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIX", 1/3, count, 24)
    (state, p) = apply_mqpm_error(state, n, p, "XXIIII", 4 + 2/3, count, 25)
    (state, p) = apply_mqpm_error(state, n, p, "IIXXII", 2/3, count, 26)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIXX", 4 + 2/3, count, 27)
    
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 11, count, 28)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, n, p, "ZIIIII", 2 + 1/3, count, 29)
    (state, p) = apply_mqpm_error(state, n, p, "IZIIII", 1/3, count, 30)
    (state, p) = apply_mqpm_error(state, n, p, "IIZIII", 1/3, count, 31)
    (state, p) = apply_mqpm_error(state, n, p, "IIIZII", 1/3, count, 32)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIZI", 1/3, count, 33)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIZ", 2 + 1/3, count, 34)
    (state, p) = apply_mqpm_error(state, n, p, "ZZIIII", 1 + 2/3, count, 35)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZIII", 1 + 2/3, count, 36)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZZII", 1 + 2/3, count, 37)

    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 38)  # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 12, count, 56)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, n, p, "XIIIII", 1/3, count, 57)
    (state, p) = apply_mqpm_error(state, n, p, "IXIIII", 1/3, count, 58)
    (state, p) = apply_mqpm_error(state, n, p, "IIXIII", 1/3, count, 59)
    (state, p) = apply_mqpm_error(state, n, p, "IIIXII", 1/3, count, 60)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIXI", 1/3, count, 61)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIX", 1/3, count, 62)
    (state, p) = apply_mqpm_error(state, n, p, "XXIIII", 4 + 2/3, count, 63)
    (state, p) = apply_mqpm_error(state, n, p, "IIXXII", 2/3, count, 64)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIXX", 4 + 2/3, count, 65)
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 11, count, 66)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, n, p, "ZIIIII", 2 + 1/3, count, 67)
    (state, p) = apply_mqpm_error(state, n, p, "IZIIII", 1/3, count, 68)
    (state, p) = apply_mqpm_error(state, n, p, "IIZIII", 1/3, count, 69)
    (state, p) = apply_mqpm_error(state, n, p, "IIIZII", 1/3, count, 70)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIZI", 1/3, count, 71)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIZ", 2 + 1/3, count, 72)
    (state, p) = apply_mqpm_error(state, n, p, "ZZIIII", 1 + 2/3, count, 73)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZIII", 1 + 2/3, count, 74)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZZII", 1 + 2/3, count, 75)


    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 76)  # pyright: ignore[reportGeneralTypeIssues]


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


def iceberg_8_clifford_error_simulation(count):
    p=0
    n=8

    state = kron(*[id for _ in range(n-2)], zerovector.T, plusvector.T)
    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 0) # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 17, count, 24)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, n, p, "XIIIIIII", 1/3, count, 25)
    (state, p) = apply_mqpm_error(state, n, p, "IXIIIIII", 1/3, count, 26)
    (state, p) = apply_mqpm_error(state, n, p, "IIXIIIII", 1/3, count, 27)
    (state, p) = apply_mqpm_error(state, n, p, "IIIXIIII", 1/3, count, 28)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIXIII", 1/3, count, 29)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIXII", 1/3, count, 30)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIXI", 1/3, count, 31)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIIX", 1/3, count, 32)
    (state, p) = apply_mqpm_error(state, n, p, "XXIIIIII", 4 + 2/3, count, 33)
    (state, p) = apply_mqpm_error(state, n, p, "IIXXIIII", 2/3, count, 34)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIXXII", 2/3, count, 35)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIXX", 4 + 2/3, count, 36)
    
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 15, count, 37)
    state = np.matmul(op, state) * np.sqrt(2)
    (state, p) = apply_mqpm_error(state, n, p, "ZIIIIIII", 2 + 1/3, count, 38)
    (state, p) = apply_mqpm_error(state, n, p, "IZIIIIII", 1/3, count, 39)
    (state, p) = apply_mqpm_error(state, n, p, "IIZIIIII", 1/3, count, 40)
    (state, p) = apply_mqpm_error(state, n, p, "IIIZIIII", 1/3, count, 41)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIZIII", 1/3, count, 42)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIZII", 1/3, count, 43)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIZI", 1/3, count, 44)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIIZ", 2 + 1/3, count, 45)
    (state, p) = apply_mqpm_error(state, n, p, "ZZIIIIII", 1 + 2/3, count, 46)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZIIIII", 1 + 2/3, count, 47)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZZIIII", 1 + 2/3, count, 48)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZZZIII", 1 + 2/3, count, 49)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZZZZII", 1 + 2/3, count, 50)

    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 51)  # pyright: ignore[reportGeneralTypeIssues]


    (op,p) = faulty_mqpm(n, "X"*n, 0, p, 17, count, 75)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, n, p, "XIIIIIII", 1/3, count, 76)
    (state, p) = apply_mqpm_error(state, n, p, "IXIIIIII", 1/3, count, 77)
    (state, p) = apply_mqpm_error(state, n, p, "IIXIIIII", 1/3, count, 78)
    (state, p) = apply_mqpm_error(state, n, p, "IIIXIIII", 1/3, count, 79)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIXIII", 1/3, count, 80)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIXII", 1/3, count, 81)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIXI", 1/3, count, 82)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIIX", 1/3, count, 83)
    (state, p) = apply_mqpm_error(state, n, p, "XXIIIIII", 4 + 2/3, count, 84)
    (state, p) = apply_mqpm_error(state, n, p, "IIXXIIII", 2/3, count, 85)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIXXII", 2/3, count, 86)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIXX", 4 + 2/3, count, 87)
    

    (op,p) = faulty_mqpm(n, "Z"*n, 0, p, 15, count, 88)
    state = np.matmul(op, state)
    (state, p) = apply_mqpm_error(state, n, p, "ZIIIIIII", 2 + 1/3, count, 89)
    (state, p) = apply_mqpm_error(state, n, p, "IZIIIIII", 1/3, count, 90)
    (state, p) = apply_mqpm_error(state, n, p, "IIZIIIII", 1/3, count, 91)
    (state, p) = apply_mqpm_error(state, n, p, "IIIZIIII", 1/3, count, 92)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIZIII", 1/3, count, 93)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIZII", 1/3, count, 94)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIZI", 1/3, count, 95)
    (state, p) = apply_mqpm_error(state, n, p, "IIIIIIIZ", 2 + 1/3, count, 96)
    (state, p) = apply_mqpm_error(state, n, p, "ZZIIIIII", 1 + 2/3, count, 97)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZIIIII", 1 + 2/3, count, 98)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZZIIII", 1 + 2/3, count, 99)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZZZIII", 1 + 2/3, count, 100)
    (state, p) = apply_mqpm_error(state, n, p, "ZZZZZZII", 1 + 2/3, count, 101)


    (state, p) = apply_storage_errors(state, n, p, 1/3, 1/3, 1/3, count, 102)  # pyright: ignore[reportGeneralTypeIssues]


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


with open(f'dump/iceberg_clifford_sim_results.txt', 'a') as output:


    output.write("Iceberg length 4")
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

    output.write(f"{all_runs_preject}, {all_runs_perror}, {all_runs_pxerror}, {all_runs_pyerror}, {all_runs_pzerror}, {all_runs_pid}, {all_runs_pout}")



    output.write("Iceberg length 6")
    all_runs_preject = 0
    all_runs_pout = 0
    all_runs_perror = 0
    all_runs_pxerror = 0
    all_runs_pyerror = 0
    all_runs_pzerror = 0
    all_runs_pid = 0

    for counter in range(95):
        pout, perror, pxerror, pyerror, pzerror, pid, p = iceberg_6_clifford_error_simulation(counter)

        all_runs_preject += (1-pout) * p
        all_runs_pout += pout * p
        all_runs_perror += perror * p
        all_runs_pxerror += pxerror * p
        all_runs_pyerror += pyerror * p
        all_runs_pzerror += pzerror * p
        all_runs_pid += pid * p

    output.write(f"{all_runs_preject}, {all_runs_perror}, {all_runs_pxerror}, {all_runs_pyerror}, {all_runs_pzerror}, {all_runs_pid}, {all_runs_pout}")


    output.write("Iceberg length 8")
    all_runs_preject = 0
    all_runs_pout = 0
    all_runs_perror = 0
    all_runs_pxerror = 0
    all_runs_pyerror = 0
    all_runs_pzerror = 0
    all_runs_pid = 0

    for counter in range(127):
        pout, perror, pxerror, pyerror, pzerror, pid, p = iceberg_8_clifford_error_simulation(counter)

        all_runs_preject += (1-pout) * p
        all_runs_pout += pout * p
        all_runs_perror += perror * p
        all_runs_pxerror += pxerror * p
        all_runs_pyerror += pyerror * p
        all_runs_pzerror += pzerror * p
        all_runs_pid += pid * p

    output.write(f"{all_runs_preject}, {all_runs_perror}, {all_runs_pxerror}, {all_runs_pyerror}, {all_runs_pzerror}, {all_runs_pid}, {all_runs_pout}")
