import os
from PIL import Image

# -------- SETTINGS --------
input_folder = "images"        # folder with original images
output_folder = "resized"      # folder to save resized images
new_size = (400, 400)          # target size (width, height)
output_format = "JPEG"         # e.g., "JPEG", "PNG"
# ---------------------------

# Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

# Loop through all files in input folder
for filename in os.listdir(input_folder):
    filepath = os.path.join(input_folder, filename)

    try:
        with Image.open(filepath) as img:
            # Resize image
            resized_img = img.resize(new_size)

            # Prepare output file path (change extension if needed)
            base_name, _ = os.path.splitext(filename)
            output_path = os.path.join(output_folder, f"{base_name}.{output_format.lower()}")

            # Save resized image
            resized_img.save(output_path, output_format)

            print(f"✅ Resized and saved: {output_path}")
    except Exception as e:
        print(f"⚠️ Skipped {filename}: {e}")

print("\n🎉 All images processed successfully!")
