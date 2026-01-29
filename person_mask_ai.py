from rembg import remove
from PIL import Image
import numpy as np
import cv2
import os

input_dir = "frames"
output_dir = "oled_ai"
os.makedirs(output_dir, exist_ok=True)

for file in sorted(os.listdir(input_dir)):
    img = Image.open(os.path.join(input_dir, file)).convert("RGB")

    # Remove background (AI)
    result = remove(img)  # returns RGBA

    result = np.array(result)

    # Alpha channel = person mask
    alpha = result[:,:,3]

    out = np.ones_like(alpha) * 255  # white bg
    out[alpha > 128] = 0             # person = black

    out = cv2.resize(out, (128,64))

    cv2.imwrite(os.path.join(output_dir, file), out)

print("AI person extraction done")
