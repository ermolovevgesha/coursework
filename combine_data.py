import pandas as pd
import os

materials = ["rust_0mcs", "rust_1mcs", "patina_0mcs", "patina_1mcs"]
dtype_dict = {
    'wavelength': float,
    'intensity': float
}
for num in range(4):
    folder_path = f"./data/LIBS_DATA/{materials[num]}/"

    dfs = []

    for i in range(40):
        file_path = os.path.join(folder_path, f"{i} импульс.txt")
        df = pd.read_csv(file_path, header=None, names=['wavelength', 'intensity'], dtype=dtype_dict)
        df.columns = pd.Index([
            f"{i}impulse_wl", 
            f"{i}impulse_intens"
        ])
        dfs.append(df)

    combined_df = pd.concat(dfs, axis=1)

    combined_df.to_csv(f"./data/LIBS_DATA/{materials[num]}_combined.csv", index=False)
 #  completed
