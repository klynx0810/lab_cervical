import pydicom, numpy as np, cv2

ds = pydicom.dcmread("C:/Users/Admin/Documents/All_file_of_klynx/LAB/Xray_cervical_20250918/study-00000/series-00008/image-00000.dcm")
img = ds.pixel_array.astype(np.float32)

# CT: đưa về Hounsfield Units (nếu có)
if "RescaleSlope" in ds and "RescaleIntercept" in ds:
    img = img * float(ds.RescaleSlope) + float(ds.RescaleIntercept)

# Windowing (ví dụ cho X-ray/CT)
wc = float(getattr(ds, "WindowCenter", np.median(img)))
ww = float(getattr(ds, "WindowWidth", img.max()-img.min()))
lo, hi = wc - ww/2, wc + ww/2
img = np.clip((img - lo) / (hi - lo), 0, 1)

# Xuất 8-bit PNG để xem nhanh
cv2.imwrite("image.png", (img*255).astype(np.uint8))
