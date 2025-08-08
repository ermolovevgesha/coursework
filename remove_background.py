from utils import load_impulses

def find_peaks(impulse, window=20, threshold_mult=2.5):
    background = (
        impulse['intensity']
        .rolling(window=window, center=True)
        .median()
        .bfill()
        .ffill()
    )
    peaks = impulse[impulse['intensity'] > threshold_mult * background]
    return peaks


data = {
    'copper_0us': load_impulses('./data/LIBS_DATA/patina_0mcs_combined.csv'),
    'copper_1us': load_impulses('./data/LIBS_DATA/patina_1mcs_combined.csv'),
    'rust_0us': load_impulses('./data/LIBS_DATA/rust_0mcs_combined.csv'),
    'rust_1us': load_impulses('./data/LIBS_DATA/rust_1mcs_combined.csv'),
}

for i in data:
    peaks_copper_0us_1impulse = find_peaks(data[i][1])
    peaks_copper_0us_40impulse = find_peaks(data[i][39])
    peaks_copper_0us_1impulse.to_csv(f"./data/Without_background/{i}_1impulse.csv", index=False)
    peaks_copper_0us_40impulse.to_csv(f"./data/Without_background/{i}_40impulse.csv", index=False)
