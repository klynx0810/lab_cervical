import os
import zipfile
import pydicom
import numpy as np
import cv2

# Folder chứa tất cả file .zip
zip_folder = r"C:/Users/Admin/Documents/All_file_of_klynx/LAB/data"
# Thư mục để lưu kết quả sau khi convert
output_root = r"C:/Users/Admin/Documents/All_file_of_klynx/LAB/converted_all"

os.makedirs(output_root, exist_ok=True)

def dcm_to_png(dcm_path, out_path):
    ds = pydicom.dcmread(dcm_path)
    img = ds.pixel_array.astype(np.float32)

    if "RescaleSlope" in ds and "RescaleIntercept" in ds:
        img = img * float(ds.RescaleSlope) + float(ds.RescaleIntercept)

    wc = float(getattr(ds, "WindowCenter", np.median(img)))
    ww = float(getattr(ds, "WindowWidth", img.max() - img.min()))
    lo, hi = wc - ww/2, wc + ww/2
    img = np.clip((img - lo) / (hi - lo), 0, 1)

    cv2.imwrite(out_path, (img * 255).astype(np.uint8))

# Bước 1: Giải nén từng file .zip
for file in os.listdir(zip_folder):
    if file.lower().endswith(".zip"):
        zip_path = os.path.join(zip_folder, file)
        extract_dir = os.path.join(output_root, file.replace(".zip", ""))
        os.makedirs(extract_dir, exist_ok=True)

        # Giải nén
        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(extract_dir)

        print(f"Đã giải nén {file} -> {extract_dir}")

        # Bước 2: Convert toàn bộ file .dcm trong thư mục vừa giải nén
        converted_dir = os.path.join(extract_dir, "converted_png")
        os.makedirs(converted_dir, exist_ok=True)

        for subdir, _, files in os.walk(extract_dir):
            for f in files:
                if f.lower().endswith(".dcm"):
                    dcm_path = os.path.join(subdir, f)
                    rel_path = os.path.relpath(dcm_path, extract_dir)
                    rel_name = rel_path.replace(os.sep, "_").replace(".dcm", ".png")
                    out_path = os.path.join(converted_dir, rel_name)

                    dcm_to_png(dcm_path, out_path)
                    print(f"Convert {dcm_path} -> {out_path}")
