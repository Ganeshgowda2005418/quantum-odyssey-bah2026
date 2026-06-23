import xarray as xr
import numpy as np
import matplotlib.pyplot as plt
import os
from glob import glob

# Input and output folders
input_folder = "data/sample"
output_folder = "data/frames"

os.makedirs(output_folder, exist_ok=True)

# Find all .nc files
files = sorted(glob(os.path.join(input_folder, "*.nc")))

print(f"Found {len(files)} files")

for i, file in enumerate(files, start=1):

    print(f"Processing: {os.path.basename(file)}")

    ds = xr.open_dataset(file)

    # Extract thermal infrared image
    img = ds["CMI"].values

    # Replace NaN values
    img = np.nan_to_num(img)

    # Normalize to 0-1
    img_norm = (img - img.min()) / (img.max() - img.min())

    # Optional downsampling (faster viewing)
    img_small = img_norm[::4, ::4]

    # Save image
    output_path = os.path.join(
        output_folder,
        f"frame_{i:03d}.png"
    )

    plt.figure(figsize=(8, 8))
    plt.imshow(img_small, cmap="Greys_r")
    plt.axis("off")

    plt.savefig(
        output_path,
        bbox_inches="tight",
        pad_inches=0,
        dpi=150
    )

    plt.close()

    print(f"Saved: {output_path}")

print("Done!")