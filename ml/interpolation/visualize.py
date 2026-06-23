import xarray as xr
import matplotlib.pyplot as plt

file_path = "data/sample/Frame1.nc"

ds = xr.open_dataset(file_path)

img = ds["CMI"].values

print("Shape:", img.shape)

plt.figure(figsize=(10, 10))
plt.imshow(img, cmap="gray")
plt.colorbar(label="Brightness Temperature")
plt.title("GOES-19 Channel 13")
plt.show()