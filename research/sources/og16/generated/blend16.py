import sys

from PIL import Image, ImageDraw, ImageFilter

ringed, slate = (Image.open(path).convert("RGB") for path in sys.argv[1:3])
mask = Image.new("L", ringed.size, 0)
ImageDraw.Draw(mask).ellipse((1140, 254, 1342, 492), fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(5))
stone = Image.blend(ringed, slate, 0.2)
ringed.paste(stone, (0, 0), mask)
ringed.save(sys.argv[3])
