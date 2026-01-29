import os, shutil

input_dir = "oled_ai"
output_dir = "oled_reduced"
os.makedirs(output_dir, exist_ok=True)

skip = 3   # change this (3 = more smooth, 5 = more memory friendly)

count = 0
new_index = 0

for file in sorted(os.listdir(input_dir)):
    if count % skip == 0:
        shutil.copy(os.path.join(input_dir, file),
                    os.path.join(output_dir, f"frame_{new_index:04d}.png"))
        new_index += 1
    count += 1

print("Reduced frames:", new_index)
