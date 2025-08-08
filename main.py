import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from utils import load_impulses, fe_peaks_0us, fe_peaks_1us, cu_peaks_0us, cu_peaks_1us

def extract_intensities(impulses, target_wl):
    intensities = []
    for impulse in impulses:
        intensities.append(impulse[impulse['wavelength'] == target_wl]['intensity'])
        
    intensities = pd.Series(intensities).interpolate().values
    return intensities

data = {
    'patina_0mcs': {
        'peaks': cu_peaks_0us(),
    },
    'patina_1mcs': {
        'peaks': cu_peaks_1us(),
    },
    'rust_0mcs': {
        'peaks': fe_peaks_0us(),
    },
    'rust_1mcs': {
        'peaks': fe_peaks_1us(),
    }
}
for i in data:
    for j in data[i]['peaks']['wavelength']:
        impulses = load_impulses(f'./data/LIBS_DATA/{i}_combined.csv')
        target_wl = j
        intensities = extract_intensities(impulses, target_wl)
        plt.figure(figsize=(10, 6))
        plt.plot(intensities, 'bo-', linewidth=1.5, markersize=5)
        plt.xlabel('Номер импульса')
        plt.ylabel('Интенсивность')
        plt.title(f'Динамика линии {target_wl} нм для меди')
        plt.grid(True)
        plt.savefig(f'./data/plots/{i}_{target_wl}.png')
