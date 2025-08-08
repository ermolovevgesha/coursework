import pandas as pd
from scipy.signal import find_peaks

def load_impulses(file_path):
    df = pd.read_csv(file_path)
    impulses = []
    for i in range(40):
        wl_col = f'{i}impulse_wl'
        intens_col = f'{i}impulse_intens'
        impulse = pd.DataFrame({
            'wavelength': df[wl_col].dropna(),
            'intensity': df[intens_col].dropna()
        })
        impulses.append(impulse)
    return impulses

def load_spectrum(file_path):
    data = pd.read_csv(file_path)
    wavelength = data['wavelength']
    intensity = data['intensity']
    return wavelength, intensity

def cu_peaks_1us(min_height=443, min_distance=10):
    impulses = load_impulses('./data/LIBS_DATA/patina_1mcs_combined.csv')
    impulse = impulses[20]
    impulse = impulse[impulse['wavelength'] > 400]
    peaks, _ = find_peaks(
        impulse['intensity'],
        height=min_height,
        distance=min_distance
    )
    return impulse.iloc[peaks]

def cu_peaks_0us(min_height=210, min_distance=10):
    impulses = load_impulses('./data/LIBS_DATA/patina_0mcs_combined.csv')
    impulse = impulses[20]
    impulse = impulse[impulse['wavelength'] > 400]
    peaks, _ = find_peaks(
        impulse['intensity'],
        height=min_height,
        distance=min_distance
    )
    return impulse.iloc[peaks]

def fe_peaks_0us(min_height=965, min_distance=10):
    impulses = load_impulses('./data/LIBS_DATA/rust_0mcs_combined.csv')
    impulse = impulses[20]
    impulse = impulse[impulse['wavelength'] > 400]
    peaks, _ = find_peaks(
        impulse['intensity'],
        height=min_height,
        distance=min_distance
    )
    return impulse.iloc[peaks]

def fe_peaks_1us(min_height=1400, min_distance=10):
    impulses = load_impulses('./data/LIBS_DATA/rust_1mcs_combined.csv')
    impulse = impulses[20]
    impulse = impulse[impulse['wavelength'] > 400]
    peaks, _ = find_peaks(
        impulse['intensity'],
        height=min_height,
        distance=min_distance
    )
    return impulse.iloc[peaks]
