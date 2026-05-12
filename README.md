#  QR Householder Compression
Project thực hiện phân tích QR bằng phương pháp Householder và ứng dụng vào:
- Nén ma trận
- Nén ảnh grayscale bằng low-rank approximation
- Đánh giá sai số và hiệu quả nén
---

## 1. Cài đặt môi trường
### 1.1 Tạo môi trường (khuyến nghị)
```bash
python -m venv venv
```
Kích hoạt:
- Window
```bash
venv\Scripts\activate
```
- Linux/Mac
```bash
source venv/bin/activate
```

### 1.2 Cài dependencies
```bash
pip install -r requirements.txt
```

## 2. Cấu trúc project
```bash
src/
│
├── main.py
├── qr.py
├── compression.py
│
├── matrix/
│   ├── matrix.txt
│
├── image/
│   ├── cameraman.png
│
├── matrix_results/
└── image_results/
```
## 3. Chạy chương trình
### 3.1 Cấu trúc lệnh
```bash
python main.py -i <input_type> -f <file_path> -k <k1> <k2> <k3> ...
```
Trong đó:
- $-i$: loại dữ liệu (matrix hoặc image)
- $-f$: đường dẫn file đầu vào (có thể bỏ nếu chạy toàn bộ thư mục)
- $-k$: danh sách các giá trị k dùng cho low-rank approximation
### 3.2 Chế độ chạy theo file
```bash
cd src
python main.py -i matrix -f matrix/matrix.txt -k 1 2 3
python main.py -i image -f image/cameraman.png -k 5 10 20 40
```
### 3.3 Chế độ chạy toàn bộ thư mục
```bash
cd src
python main.py -i matrix -k 1 2 3 5
python main.py -i image -k 5 10 20 40
```

## 4. Kết quả đầu ra
Sau khi chạy, hệ thống tạo:
- Matrix mode:
```bash
matrix_results/
└── test_file_name/
    ├── A.txt
    ├── Q.txt
    ├── R.txt
    ├── A_k_1.txt
    ├── A_k_2.txt
    .
    .
    .
    ├── error_plot.png
    └── compression_ratio.png
```
- Image mode:
```bash
image_results/
└── cameraman/
    ├── original.png
    ├── Q.txt
    ├── R.txt
    ├── compressed_k_10.png
    ├── compressed_k_100.png
    .
    .
    .
    ├── error_plot.png
    └── compression_ratio.png
```
## 5. Giao diện ứng dụng

Ứng dụng được xây dựng bằng Streamlit, cung cấp giao diện trực quan để thực hiện nén dữ liệu bằng QR decomposition (Householder) theo hai chế độ: **Image** và **Matrix**.

### 5.1 Chế độ Image
Chức năng:
- Upload ảnh đầu vào (PNG, JPG, JPEG)
- Chuyển ảnh sang grayscale
- Thực hiện QR decomposition
- Xấp xỉ ảnh với nhiều giá trị $k$
- Hiển thị:
  - Ảnh gốc
  - Ảnh tái tạo theo từng $k$
  - Biểu đồ sai số tương đối
  - Biểu đồ compression ratio

### 5.2 Chế độ Matrix
Chức năng:
- Nhập ma trận trực tiếp (theo từng dòng)
- Thực hiện QR decomposition
- Xấp xỉ ma trận theo nhiều giá trị $k$
- Hiển thị:
  - Ma trận đầu vào
  - Ma trận $Q, R$
  - Các ma trận $A_k$
  - Biểu đồ sai số tương đối
  - Biểu đồ compression ratio

### 5.3 Mục tiêu trực quan hóa
Giao diện giúp:
- Quan sát sự giảm sai số khi tăng $k$
- Quan sát trade-off giữa chất lượng và mức nén
- Minh họa rõ ý tưởng low-rank approximation trong thực tế