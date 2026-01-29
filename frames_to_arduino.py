from PIL import Image
import os

folder = "oled_reduced"

frame_index = 0
for file in sorted(os.listdir(folder)):
    img = Image.open(os.path.join(folder, file)).convert("1")
    pixels = img.load()

    data = []
    for y in range(64):
        for x in range(0, 128, 8):
            byte = 0
            for bit in range(8):
                byte |= (pixels[x+bit, y] == 255) << (7-bit)
            data.append(byte)

    print(f"const unsigned char frame{frame_index}[] PROGMEM = {{")
    print(",".join("0x%02X" % b for b in data))
    print("};\n")
    frame_index += 1
