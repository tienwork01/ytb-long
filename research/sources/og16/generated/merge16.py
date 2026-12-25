import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter

SHARK = (70, 425, 850, 775)
SHARK_BODY = (400, 600)
SCALE = 1.24
PLACE = (38, 422)

clean, fossil = (Image.open(path).convert("RGB") for path in sys.argv[1:3])


def feathered(size, shape, blur):
    mask = Image.new("L", size, 0)
    shape(ImageDraw.Draw(mask))
    return mask.filter(ImageFilter.GaussianBlur(blur))


def shark_matte(picture):
    dark = picture.convert("L").point(lambda level: 255 if level < 105 else 0)
    ImageDraw.floodfill(dark, SHARK_BODY, 128)
    return dark.point(lambda level: 255 if level == 128 else 0)


old_shark = shark_matte(fossil)
grown = tuple(round(length * SCALE) for length in (SHARK[2] - SHARK[0], SHARK[3] - SHARK[1]))
new_shark = Image.new("L", fossil.size, 0)
new_shark.paste(old_shark.crop(SHARK).resize(grown, Image.LANCZOS), PLACE)
enlarged = fossil.copy()
enlarged.paste(fossil.crop((610, 428, 730, 492)), (425, 428), feathered((120, 64), lambda draw: draw.rectangle((12, 10, 108, 54), fill=255), 6))
enlarged.paste(fossil.crop(SHARK).resize(grown, Image.LANCZOS), PLACE)
old_covered = old_shark.filter(ImageFilter.MaxFilter(19)).filter(ImageFilter.GaussianBlur(4))
new_outline = new_shark.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(2))
hugging = ImageChops.lighter(old_covered, new_outline)

merged = fossil.copy()
right = feathered(clean.size, lambda draw: draw.polygon([(1450, -80), (1400, 60), (1420, 330), (1330, 500), (1130, 560), (1090, 440), (1060, 420), (1070, 560), (1210, 760), (1290, 800), (1330, 1050), (1800, 1050), (1800, -80)], fill=255), 10)
merged.paste(clean, (0, 0), right)
held = feathered(clean.size, lambda draw: draw.polygon([(1040, 190), (1330, 190), (1425, 300), (1425, 470), (1330, 500), (1215, 540), (1130, 560), (1040, 500)], fill=255), 9)
merged.paste(fossil, (0, 0), held)
merged.paste(enlarged, (0, 0), hugging)
merged.save(sys.argv[3])
