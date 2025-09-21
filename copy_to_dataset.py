import os
import shutil

# Thư mục gốc chứa tất cả kết quả convert
converted_root = r"C:/Users/Admin/Documents/All_file_of_klynx/LAB/converted_all"
# Thư mục dataset gom tất cả ảnh
dataset_dir = r"C:/Users/Admin/Documents/All_file_of_klynx/LAB/dataset"

os.makedirs(dataset_dir, exist_ok=True)

count = 0
print(f"Đang duyệt thư mục: {converted_root}")

for subdir, _, files in os.walk(converted_root):
    for f in files:
        if f.lower().endswith(".png"):
            src = os.path.join(subdir, f)
            dst = os.path.join(dataset_dir, f)

            # tránh trùng tên bằng cách thêm prefix từ thư mục cha
            prefix = os.path.basename(os.path.dirname(subdir))
            base, ext = os.path.splitext(f)
            dst = os.path.join(dataset_dir, f"{prefix}_{base}{ext}")

            # nếu vẫn trùng thì thêm chỉ số
            i = 1
            while os.path.exists(dst):
                dst = os.path.join(dataset_dir, f"{prefix}_{base}_{i}{ext}")
                i += 1

            shutil.copy2(src, dst)
            print(f"Copy {src} -> {dst}")
            count += 1

print(f"\nTổng cộng đã copy {count} ảnh vào thư mục {dataset_dir}")
