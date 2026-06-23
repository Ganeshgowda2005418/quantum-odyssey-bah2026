import xarray as xr
import numpy as np
import matplotlib.pyplot as plt

img1 = xr.open_dataset("data/sample/Frame1.nc")["CMI"].values
img2 = xr.open_dataset("data/sample/Frame2.nc")["CMI"].values

# Calculate difference
diff = np.abs(img2 - img1)

print("Mean difference:", np.nanmean(diff))
print("Max difference:", np.nanmax(diff))

plt.figure(figsize=(10,10))
plt.imshow(diff, cmap="hot")
plt.colorbar()
plt.title("Difference Between Frames")
plt.show()