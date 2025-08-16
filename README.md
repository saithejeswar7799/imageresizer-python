# 🖼️ Image Resizer Tool

## 📌 Objective
This tool automates the process of resizing and converting images in **batch** using Python and the **Pillow** library.

---

## 📂 Folder Structure

---

## ⚙️ How It Works
1. The script reads all images from the **`images/`** folder.  
2. Each image is resized to a fixed size (default: `400x400`).  
3. Images are converted into the chosen format (default: `JPEG`).  
4. Resized images are saved inside the **`resized/`** folder.  

---

## 🚀 Usage

### 1. Install dependencies
```bash
pip install pillow
2. Place images

Put all the original images inside the images/ folder.

Supported formats: .jpg, .jpeg, .png, .gif, etc.

3. Run the script
python resizer.py

4. Get results

The resized and converted images will be stored in the resized/ folder.

🛠️ Configuration

You can change settings in resizer.py:

input_folder = "images"        # Folder with original images
output_folder = "resized"      # Folder to save resized images
new_size = (400, 400)          # Target size (width, height)
output_format = "JPEG"         # Output format: "JPEG", "PNG", etc.

✅ Example

Suppose you place 3 images in images/:

cat.png
dog.jpg
bird.jpeg


After running the script, you will get in resized/:
cat.jpeg
dog.jpeg
bird.jpeg

