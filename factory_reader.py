import csv
from Factory import Factory_Schedule, Hardware
import mpmath

def read_entanglement_boosting(filename:str, hw: Hardware) -> list[Factory_Schedule]:
    factories = []
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if len(row) == 9:
                name=row[0]
                pout=mpmath.mpf(row[1])
                pxerror=mpmath.mpf(row[2])
                pyerror=mpmath.mpf(row[3])
                pzerror=mpmath.mpf(row[4])
                duration=int(row[5])
                qubits=int(row[6])
                inputs=int(row[7])
                outputs=int(row[8])

                factory = Factory_Schedule(
                    name = name,
                    pxerror=pxerror,
                    pyerror=pyerror,
                    pzerror=pzerror,
                    output_distance= int(name[24]),
                    production_rate_per_operation= hw.bell_rate_per_op * pout / inputs,
                    storage_qubits= qubits,
                    max_factory_qubits=0,
                    factory_spacetime=0,
                    outputs=1
                )
                factories.append(factory)
    return factories

def read_factories(filename: str) -> list[Factory_Schedule]:
    factories = []
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if len(row) == 10:
                factories.append(Factory_Schedule(
                    name=row[0],
                    pxerror=mpmath.mpf(row[1]),
                    pyerror=mpmath.mpf(row[2]),
                    pzerror=mpmath.mpf(row[3]),
                    output_distance = int(row[4]),
                    production_rate=mpmath.mpf(row[5]),
                    storage_qubits=int(row[6]),
                    max_factory_qubits=int(row[7]),
                    factory_spacetime=int(row[8]),
                    outputs=int(row[9])))
    return factories