from Factory import *
from factory_reader import *
from base_factories import *
import csv

hw = Hardware(1e-4, 1e-2, 1e-6, 50e-9, GateSurfaceCode())
max_depth = 9
max_distance = 35
min_error = 1e-20
pruning_factor_error = 0.9
pruning_factor_2 = 0.999

entanglement_boosting_file = f"dump/entanglement_boosting-{hw.phys_e}-{hw.bell_e}-v2.csv"


def prune_and_add(bulk: list[Factory_Schedule], list: list[Factory_Schedule]):
    pruned_bulk = []
    pruned_list = []
    for i in range(len(bulk)):
        factory = bulk[i]
        exists_better = False
        for another_factory in list + bulk:
            if another_factory == None:
                continue
            if another_factory.name == factory.name:
                continue 
            if ((another_factory.minperror * pruning_factor_error <= factory.minperror and \
                        another_factory.perror * pruning_factor_error <= factory.perror)\
                        or (another_factory.perror < min_error)) and \
                another_factory.factory_spacetime_per_output * pruning_factor_2 <= factory.factory_spacetime_per_output and \
                another_factory.storage_qubits * pruning_factor_2 <= factory.storage_qubits and \
                another_factory.production_rate_per_operation >= factory.production_rate_per_operation * pruning_factor_2:

                bulk[i] = None
                break


    for i in range(len(list)):
        factory = list[i]
        exists_better = False
        for another_factory in list + bulk:
            if another_factory == None:
                            continue
            if another_factory.name == factory.name:
                continue 
            if ((another_factory.minperror * pruning_factor_error <= factory.minperror and \
                        another_factory.perror * pruning_factor_error <= factory.perror)\
                        or (another_factory.perror < min_error)) and \
                another_factory.factory_spacetime_per_output * pruning_factor_2 <= factory.factory_spacetime_per_output and \
                another_factory.storage_qubits * pruning_factor_2 <= factory.storage_qubits and \
                another_factory.production_rate_per_operation >= factory.production_rate_per_operation * pruning_factor_2:

                list[i] = None 
                break
    pruned_bulk = [f for f in bulk if f != None]
    pruned_list = [f for f in list if f != None]
    for f in pruned_list:
         pruned_bulk.append(f)
    return pruned_bulk, pruned_list




entanglement_boosting = read_entanglement_boosting(entanglement_boosting_file, hw)

factories = entanglement_boosting
previous_layer = entanglement_boosting



for layer in range(max_depth):
    next_layer = []
    print(len(previous_layer))              
    for previous_factory in previous_layer:
        
        if previous_factory.perror < min_error:
            continue
        for base_factory in base_factories:
            minperror = 1
            for d in range(previous_factory.output_distance, max_distance, 2):
                factory = add_factory(previous_factory, hw, d, base_factory)
                if minperror / factory.minperror > 1.01:
                    minperror = factory.minperror
                else:
                    break 
                next_layer.append(factory)
    (factories, previous_layer) = prune_and_add(factories, next_layer)
    with open(f'dump/layer{layer}.csv', "w") as csvfile:
        writer = csv.writer(csvfile)
        for factory in factories:
            writer.writerow([factory.name, factory.perror, factory.storage_qubits, factory.factory_spacetime_per_output, 1/factory.production_rate_per_operation])
              