import matplotlib.pyplot as plt

from utils import load_spectrum

REFERENCE_LINES = {
    'copper': [
        (465.1, "Cu I"), 
        (424.85, "Cu I"),
        (510.55, "Cu I"),
        (515.35, "Cu I"),
        (521.82, "Cu I")
    ],
    'iron': [
        (440.43, "Fe I"),
        (495.83, "Fe I"),
        (427.17, "Fe I"),
        (419.95, "Fe I"),
        (406.4, "Fe I"),
        (523.43, "Fe I"),
    ]
}

def plot_spectrum(wavelength, intensity, path, title='Спектр ЛАЭС', reference_lines=None):
    plt.figure(figsize=(12, 6))
    plt.plot(wavelength, intensity, label='Спектр')
    
    if reference_lines:
        for wl, element in reference_lines:
            plt.axvline(wl, color='r', linestyle='--', alpha=0.5)
            plt.text(
                x=wl + 0.2, 
                y=0.9 * max(intensity),
                s=f'{element}\n{wl:.2f} нм',
                rotation=90,
                fontsize=8,
                color='red',
                verticalalignment='top'
            )
    
    plt.xlabel('Длина волны (нм)')
    plt.ylabel('Интенсивность (отн. ед.)')
    plt.title(title)
    plt.grid()
    plt.tight_layout()
    plt.savefig(path)
    plt.close()
    
data = {
    'copper_0us': {
        'titles': ['Монета 0 мкс 1 импульс', 'Монета 0 мкс 40 импульс'],
        'lines': REFERENCE_LINES['copper']
    },
    'copper_1us': {
        'titles': ['Монета 1 мкс 1 импульс', 'Монета 1 мкс 40 импульс'],
        'lines': REFERENCE_LINES['copper']
    },
    'rust_0us': {
        'titles': ['Железо 0 мкс 1 импульс', 'Железо 0 мкс 40 импульс'],
        'lines': REFERENCE_LINES['iron']
    },
    'rust_1us': {
        'titles': ['Железо 1 мкс 1 импульс', 'Железо 1 мкс 40 импульс'],
        'lines': REFERENCE_LINES['iron']
    }
}

for i in data:
    wavelength, intensity = load_spectrum(f'./data/Without_background/{i}_1impulse.csv')
    plot_spectrum(wavelength, intensity, f'./data/plots/{i}_1impulse.png', title=data[i]['titles'][0], reference_lines=data[i]['lines'])

    wavelength, intensity = load_spectrum(f'./data/Without_background/{i}_40impulse.csv')
    plot_spectrum(wavelength, intensity, f'./data/plots/{i}_40impulse.png', title=data[i]['titles'][1], reference_lines=data[i]['lines'])
