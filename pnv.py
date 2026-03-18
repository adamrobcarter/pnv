import countoscope_private as countoscope
import numpy as np
import joblib
memory = joblib.Memory('./cache', verbose=0)

def run_pnv(data, metadata, box_sizes, frame_deltas):
    """
    
    :param data: a numpy array with columns x, y, t (in that order)
    :param box_sizes: a list of box sizes to test
    :param frame_deltas: a list of frame deltas to test
    """
    sep_sizes = 10 - box_sizes
    results = run_pnv_internal(data, metadata, box_sizes, sep_sizes, frame_deltas)
    return results


# @memory.cache
def run_pnv_internal(data, metadata, box_sizes, sep_sizes, frame_deltas):
    results = countoscope.calculate_N1N2(
        data, sep_sizes=sep_sizes, frame_deltas=frame_deltas,
        window_size_x=metadata['Lx'], window_size_y=metadata['Ly'],
        box_sizes=box_sizes, direction='x'
    )
    
    return results