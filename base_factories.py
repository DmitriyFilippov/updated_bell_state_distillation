from Factory import *

class Base_Factory:
    duration = 0
    patches = 0
    inputs = 0
    outputs = 0
    name = ""
    def preject(self, p, px, py, pz):
        return 0
    def pxerror(self, p, px, py, pz):
        return 0
    def pyerror(self, p, px, py, pz):
        return 0
    def pzerror(self, p, px, py, pz):
        return 0

def add_factory(previous_factory: Factory_Schedule, hw: Hardware, output_distance, base_factory: Base_Factory):
    count = previous_factory.outputs
    input_distance = previous_factory.output_distance
    duration = hw.ecc.time_steps_per_error_cycle(output_distance) * base_factory.duration
    qubits = hw.ecc.qubits_per_patch(output_distance) * base_factory.patches
    storage_qubits = hw.ecc.qubits_per_patch(input_distance) * base_factory.inputs * count
    average_store_time = (base_factory.inputs / 2) / previous_factory.production_rate_per_operation
    storage_error = hw.ecc.get_idling_errors(input_distance, hw.phys_e, average_store_time) / 3
    px = previous_factory.pxerror + storage_error
    py = previous_factory.pyerror + storage_error
    pz = previous_factory.pzerror + storage_error
    p = hw.ecc.logical_error_rate(output_distance, hw.phys_e)
    
    preject = base_factory.preject(p, px, py, pz)
    pout = 1-preject
    pxerror = base_factory.pxerror(p, px, py, pz)
    pyerror = base_factory.pyerror(p, px, py, pz)
    pzerror = base_factory.pzerror(p, px, py, pz)


    production_rate = (previous_factory.production_rate_per_operation / base_factory.inputs) * base_factory.outputs * pout
    spacetime = duration * qubits * count / pout
    

    factory = Factory_Schedule(
        name= previous_factory.name + f" -> {base_factory.name} {input_distance} {output_distance}",
        pxerror=pxerror,
        pyerror=pyerror,
        pzerror=pzerror,
        output_distance=output_distance,
        production_rate_per_operation=production_rate,
        storage_qubits=previous_factory.storage_qubits + storage_qubits,
        max_factory_qubits=max(previous_factory.max_factory_qubits, qubits),
        factory_spacetime=previous_factory.factory_spacetime * base_factory.inputs + spacetime,
        outputs=count*base_factory.outputs
    )

    return factory

class zrep(Base_Factory):
    duration = 2
    patches = 2
    inputs = 2
    outputs = 1
    name = "zrep"
    def preject(self, p, px, py, pz):
        return 2 * py + 2 * px + (4 + 2/3) * p
    def pxerror(self, p, px, py, pz):
        return py * py + px * px + (2/3) * p
    def pyerror(self, p, px, py, pz):
        return 2 * px * py + (2/3) * p
    def pzerror(self, p, px, py, pz):
        return 2 * pz + (5 + 1/3) * p

class xrep(Base_Factory):
    duration = 2
    patches = 2
    inputs = 2
    outputs = 1
    name = "xrep"
    def preject(self, p, px, py, pz):
        return 2 * py + 2 * pz + (4 + 2/3) * p
    def pxerror(self, p, px, py, pz):
        return 2 * px + (5 + 1/3) * p
    def pyerror(self, p, px, py, pz):
        return 2 * pz * py + (2/3) * p
    def pzerror(self, p, px, py, pz):
        return pz * pz + py * py + (2/3) * p

class perfect_fast(Base_Factory):
    duration = 3
    patches = 17
    inputs = 5
    outputs = 1
    name = "perfect"
    def preject(self, p, px, py, pz):
        return 5 * pz + 5 * py + 5 * px + (91 + 2/3) * p 
    def pxerror(self, p, px, py, pz):
        return 5 * px * pz * pz + 5 * px * py * py + 10 * p
    def pyerror(self, p, px, py, pz):
        return 5 * py * pz * pz + 5 * py * px * px + (7 + 1/3) * p
    def pzerror(self, p, px, py, pz):
        return 5 * pz * py * py + 5 * pz * px * px + (2/3) * p

class iceberg_fast_4(Base_Factory):
    duration = 2
    patches = 19
    inputs = 4
    outputs = 2
    name = "iceberg_4"
    def preject(self, p, px, py, pz):
        return  4 * px + 4 * py + 4 * pz + (38 + 2/3) * p
    def pxerror(self, p, px, py, pz):
        return  4 * py * py + 8 * px * px + 28 * p 
    def pyerror(self, p, px, py, pz):
        return 4 * py * py + (1 + 1/3) * p 
    def pzerror(self, p, px, py, pz):
        return 4 * py * py + 8 * pz * pz + 18 * p

class iceberg_fast_6(Base_Factory):
    duration = 2
    patches = 31
    inputs = 6
    outputs = 4
    name = "iceberg_6"
    def preject(self, p, px, py, pz):
        return 6 * pz + 6 * py + 6 * px + (61 + 2/3) * p 
    def pxerror(self, p, px, py, pz):
        return 16 * py * py + 32 * px * px + (69 + 1/3) * p 
    def pyerror(self, p, px, py, pz):
        return 16 * py * py + (2 + 2/3) * p 
    def pzerror(self, p, px, py, pz):
        return 16 * py * py + 32 * pz * pz + (45 + 2/3) * p

class iceberg_fast_8(Base_Factory):
    duration = 2
    patches = 43
    inputs = 8
    outputs = 6
    name = "iceberg_8"
    def preject(self, p, px, py, pz):
        return 8 * pz + 8 * py + 8 * px
    def pxerror(self, p, px, py, pz):
        return 
    def pyerror(self, p, px, py, pz):
        return 
    def pzerror(self, p, px, py, pz):
        return 

base_factories = [zrep(), xrep(), perfect_fast(), iceberg_fast_4(), iceberg_fast_6()]