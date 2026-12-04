import math
import mpmath

class ECC:
    def logical_error_rate(self, dist: int, phys_e: mpmath.mpf) -> mpmath.mpf:
        return 0
    def qubits_per_patch(self, dist: int) -> int:
        return 0
    
    def time_steps_per_error_cycle(self, dist: int) -> int:
        return 0

    def min_distance(self, operation_error_budget: mpmath.mpf, phys_e: mpmath.mpf) -> int:
        return 0

    def get_idling_errors(self, dist: int, phys_e: mpmath.mpf, duration_in_operations: int)-> mpmath.mpf:
        return self.logical_error_rate(dist, phys_e) * duration_in_operations / self.time_steps_per_error_cycle(dist)
    
class GateSurfaceCode(ECC):

    def logical_error_rate(self, dist: int, phys_e: mpmath.mpf) -> mpmath.mpf:
        return 0.03 * ((phys_e / 0.01) ** int((dist+1)/2))
    
    def qubits_per_patch(self, dist: int):
        return 2 * (dist ** 2) 
    
    def time_steps_per_error_cycle(self, dist: int):
        return 6 * dist

    def min_distance(self, operation_error_budget: mpmath.mpf, phys_e: mpmath.mpf):
        min_distance = math.ceil(2 * math.log(operation_error_budget / 0.03) / math.log(phys_e / 0.01) - 1)
        if min_distance % 2 != 1:
            min_distance += 1
        return min_distance

class MeasurementSurfaceCode(ECC):

    def logical_error_rate(self, dist: int, phys_e: mpmath.mpf) -> mpmath.mpf:
        return 0.08 * ((phys_e / 0.0015) ** int((dist+1)/2))
    
    def qubits_per_patch(self, dist: int):
        return 2 * (dist ** 2)
    
    def time_steps_per_error_cycle(self, dist: int):
        return 20 * dist
    
    def min_distance(self, operation_error_budget: mpmath.mpf, phys_e: float):
        min_distance = math.ceil(2 * math.log(operation_error_budget / 0.08) / math.log(phys_e /  0.0015) - 1)
        if min_distance % 2 != 1:
            min_distance += 1
        return min_distance

class HastingsHaahCode(ECC):

    def logical_error_rate(self, dist: int, phys_e: mpmath.mpf) -> mpmath.mpf:
        return 0.07 * ((phys_e / 0.01) ** int((dist+1)/2))
    
    def qubits_per_patch(self, dist: int):
        return 4 * (dist ** 2) + 8 * (dist-1)
    
    def time_steps_per_error_cycle(self, dist: int):
        return 3 * dist
    
    def min_distance(self, operation_error_budget: mpmath.mpf, phys_e: float):
        min_distance = math.ceil(2 * math.log(operation_error_budget / 0.07) / math.log(phys_e /  0.01) - 1)
        if min_distance % 2 != 1:
            min_distance += 1
        return min_distance


class Hardware:
    def __init__(self, 
                 phys_e: mpmath.mpf, 
                 bell_e: mpmath.mpf, 
                 bell_time_in_seconds: float, 
                 op_time_in_seconds: float, 
                 ecc: ECC):
        self.phys_e = phys_e
        self.bell_e = bell_e
        self.op_time_in_seconds = op_time_in_seconds
        self.bell_time_in_second = bell_time_in_seconds
        self.bell_time_in_ops = bell_time_in_seconds / op_time_in_seconds
        self.ecc = ecc
        self.bell_rate_per_second = 1 / self.bell_time_in_second
        self.bell_rate_per_op = 1 / self.bell_time_in_ops

    def get_logical_bell_rate(self, logical_time_step):
        """
        Returns the number of bell states produced per logical time step
        """
        return logical_time_step / self.bell_time


class Factory_Schedule:
    def __init__(self, name, pxerror: mpmath.mpf, pyerror: mpmath.mpf, pzerror: mpmath.mpf, output_distance,
                  production_rate_per_operation: mpmath.mpf, storage_qubits: mpmath.mpf, max_factory_qubits: mpmath.mpf, 
                  factory_spacetime: mpmath.mpf, outputs):
        self.name = name 
        self.pxerror = pxerror
        self.pyerror = pyerror
        self.pzerror = pzerror
        self.output_distance = output_distance
        self.production_rate_per_operation = production_rate_per_operation
        self.storage_qubits = storage_qubits 
        self.max_factory_qubits = max_factory_qubits
        self.factory_spacetime = factory_spacetime
        self.outputs = outputs

        self.perror = pxerror + pzerror + pyerror
        self.minperror = min(pxerror, pyerror, pzerror)
        self.factory_spacetime_per_output = factory_spacetime / outputs

