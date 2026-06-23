import imageio.v2 as imageio
from glob import glob

frames = []

for file in sorted(glob("data/frames/*.png")):
    frames.append(imageio.imread(file))

imageio.mimsave(
    "data/frames/goes_animation.gif",
    frames,
    duration=0.5
)

print("GIF created!")