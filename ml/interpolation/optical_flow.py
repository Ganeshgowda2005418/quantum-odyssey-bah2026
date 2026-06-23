import xarray as xr
import cv2
import numpy as np
import matplotlib.pyplot as plt

print("Loading satellite frames...")

# Load NetCDF files
ds1 = xr.open_dataset("data/sample/13_05.nc")
ds2 = xr.open_dataset("data/sample/13_15.nc")

# Extract CMI data
img1_raw = ds1["CMI"].values
img2_raw = ds2["CMI"].values

# Replace NaN values
img1_raw = np.nan_to_num(img1_raw)
img2_raw = np.nan_to_num(img2_raw)

print("Original shape:", img1_raw.shape)

# Use same normalization range
combined_min = min(np.min(img1_raw), np.min(img2_raw))
combined_max = max(np.max(img1_raw), np.max(img2_raw))

img1 = ((img1_raw - combined_min) /
        (combined_max - combined_min) * 255).astype(np.uint8)

img2 = ((img2_raw - combined_min) /
        (combined_max - combined_min) * 255).astype(np.uint8)

# Crop active cloud region
img1 = img1[1500:3000, 1500:3000]
img2 = img2[1500:3000, 1500:3000]

print("Crop shape:", img1.shape)

# Difference check
diff = np.abs(img2.astype(np.int16) - img1.astype(np.int16))

print("Mean Difference:", np.mean(diff))
print("Max Difference:", np.max(diff))

# Optical Flow
print("Calculating optical flow...")

flow = cv2.calcOpticalFlowFarneback(
    img1,
    img2,
    None,
    pyr_scale=0.5,
    levels=3,
    winsize=25,
    iterations=5,
    poly_n=7,
    poly_sigma=1.5,
    flags=0
)

# Flow magnitude
magnitude = np.sqrt(
    flow[..., 0]**2 +
    flow[..., 1]**2
)

print("Flow Min:", flow.min())
print("Flow Max:", flow.max())
print("Magnitude Max:", magnitude.max())

# ----------------------------
# Magnitude Visualization
# ----------------------------

plt.figure(figsize=(10, 8))
plt.imshow(magnitude, cmap="jet")
plt.colorbar(label="Motion Magnitude")
plt.title("Optical Flow Magnitude")
plt.savefig(
    "docs/results/optical_flow_magnitude.png",
    bbox_inches="tight"
)
plt.close()
# ----------------------------
# Vector Visualization
# ----------------------------

step = 30

y, x = np.mgrid[
    step//2:magnitude.shape[0]:step,
    step//2:magnitude.shape[1]:step
]

fx = flow[y, x, 0]
fy = flow[y, x, 1]

plt.figure(figsize=(10, 8))
plt.imshow(img1, cmap="gray")
plt.quiver(
    x,
    y,
    fx,
    fy,
    color="red",
    scale=50
)
plt.title("Optical Flow Vectors")
plt.savefig(
    "docs/results/optical_flow_vectors.png",
    bbox_inches="tight"
)
plt.close()

print("Done!")