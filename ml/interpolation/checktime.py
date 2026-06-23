import xarray as xr

files = [
    "data/sample/Frame1.nc",
    "data/sample/Frame2.nc",
    "data/sample/Frame3.nc"
]

for file in files:
    ds = xr.open_dataset(file)
    print(file)
    print(ds["t"].values)
    print("-" * 30)