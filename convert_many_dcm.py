import os
import pydicom
import numpy as np
import cv2

# Thư mục gốc chứa các study/series
root_dir = r"C:/Users/Admin/Documents/All_file_of_klynx/LAB/Xray_cervical_20250918"

# Thư mục để lưu ảnh PNG
output_dir = os.path.join(root_dir, "converted_png")
os.makedirs(output_dir, exist_ok=True)

def dcm_to_png(dcm_path, out_path):
    ds = pydicom.dcmread(dcm_path)
    img = ds.pixel_array.astype(np.float32)

    # CT: đưa về Hounsfield Units (nếu có)
    if "RescaleSlope" in ds and "RescaleIntercept" in ds:
        img = img * float(ds.RescaleSlope) + float(ds.RescaleIntercept)

    # Windowing (nếu có metadata, nếu không lấy median và min/max)
    wc = float(getattr(ds, "WindowCenter", np.median(img)))
    ww = float(getattr(ds, "WindowWidth", img.max() - img.min()))
    lo, hi = wc - ww/2, wc + ww/2
    img = np.clip((img - lo) / (hi - lo), 0, 1)

    # Xuất ra PNG 8-bit
    cv2.imwrite(out_path, (img * 255).astype(np.uint8))

# Duyệt tất cả file .dcm trong thư mục gốc
for subdir, _, files in os.walk(root_dir):
    for file in files:
        if file.lower().endswith(".dcm"):
            dcm_path = os.path.join(subdir, file)
            rel_path = os.path.relpath(dcm_path, root_dir)  # giữ cấu trúc thư mục
            rel_name = rel_path.replace(os.sep, "_").replace(".dcm", ".png")
            out_path = os.path.join(output_dir, rel_name)

            print(f"Converting {dcm_path} -> {out_path}")
            dcm_to_png(dcm_path, out_path)
