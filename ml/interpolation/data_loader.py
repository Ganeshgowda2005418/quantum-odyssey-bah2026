import xarray as xr

print("Opening file...")

file_path = "data/sample/Frame1.nc"

ds = xr.open_dataset(file_path)

print("Dataset loaded!")
print(ds)