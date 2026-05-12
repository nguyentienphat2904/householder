# PHÂN TÍCH QR BẰNG PHÉP BIẾN ĐỔI HOUSEHOLDER

## 1. Giới thiệu
Phân tích $QR$ là một kỹ thuật quan trọng trong đại số tuyến tính, dùng để phân rã một ma trận thực $A∈R^{m×n}$ dưới dạng 

$$A = QR$$

trong đó:
- $Q∈R^{m×m}$ là ma trận trực giao $Q^TQ = I$
- $R∈R^{m×n}$ là ma trận tam giác trên

Phân tích QR được ứng dụng trong:
- Giải hệ phương trình tuyến tính
- Bài toán bình phương tối thiểu
- Tính trị riêng
- Nén dữ liệu và giảm hạng ma trận

Trong đề tài này, phương pháp được sử dụng để xây dựng phân tích QR là phép phản xạ Householder.

## 2. Cơ sở lý thuyết của phân tích QR
### 2.1 Định nghĩa
Cho ma trận

$$A∈R^{m×n}, m≥n$$

Ta cần tìm 

$$Q∈R^{m×m}, R∈R^{m×n}$$

sao cho 
$$A = QR$$

với
- $Q$ là ma trận trực giao
- $R$ là ma trận tam giác trên

### 2.2 Ý nghĩa của phân tích QR
Phân tích QR giúp chuyển đổi ma trận bất kỳ thành tích của:

- một phép quay/phản xạ (Q),
- và một ma trận đơn giản hơn (R).

Điều này rất hữu ích trong tính toán số vì:

- ma trận trực giao ổn định số,
- tránh phải tính ma trận nghịch đảo,
- giảm sai số làm tròn.

## 3. Phép biến đổi Householder
### 3.1 Ý tưởng
Phép phản xạ Householder dùng để biến đổi một vector thành vector chỉ còn phần tử đầu tiên khác 0.

Cho vector $x∈R^n$, ta muốn tìm ma trận trực giao H sao cho:

$$
Hx =
\begin{bmatrix}
\pm \|x\| \\
0 \\
\vdots \\
0
\end{bmatrix}
$$

Ma trận H được gọi là ma trận Householder.
### 3.2 Công thức ma trận Householder

Đặt:

$$
u = x + \alpha e_1
$$

trong đó:

$$
e_1 = (1,0,\dots,0)^T
$$

$$
\alpha = \operatorname{sign}(x_1)\|x\|
$$

Sau đó chuẩn hóa:

$$
v = \frac{u}{\|u\|}
$$

Ma trận Householder:

$$
H = I - 2vv^T
$$

### 3.3 Tính chất

Ma trận Householder có các tính chất:

#### Trực giao

$$
H^TH = I
$$

#### Đối xứng

$$
H^T = H
$$

#### Bảo toàn chuẩn

$$
\|Hx\| = \|x\|
$$

## 4. Xây dựng thuật toán QR bằng Householder

### 4.1 Ý tưởng tổng quát

Ta lần lượt triệt tiêu các phần tử dưới đường chéo chính của ma trận \(A\).

Ví dụ:

$$
A =
\begin{bmatrix}
* & * & * \\
* & * & * \\
* & * & * \\
* & * & *
\end{bmatrix}
$$

Sau bước 1:

$$
H_1A =
\begin{bmatrix}
* & * & * \\
0 & * & * \\
0 & * & * \\
0 & * & *
\end{bmatrix}
$$

Sau bước 2:

$$
H_2H_1A =
\begin{bmatrix}
* & * & * \\
0 & * & * \\
0 & 0 & * \\
0 & 0 & *
\end{bmatrix}
$$

Tiếp tục cho đến khi thu được ma trận tam giác trên \(R\).

### 4.2 Công thức xây dựng

Tại bước \(k\):

#### Bước 1: Lấy vector cột

$$
x = A_{k:m,k}
$$

#### Bước 2: Tạo vector Householder

$$
u = x + \operatorname{sign}(x_1)\|x\|e_1
$$

$$
v = \frac{u}{\|u\|}
$$

#### Bước 3: Tạo phản xạ

$$
H_k = I - 2vv^T
$$

#### Bước 4: Cập nhật ma trận

$$
A \leftarrow H_kA
$$

Sau tất cả các bước:

$$
R = H_{n-1}\cdots H_1A
$$

và:

$$
Q = H_1H_2\cdots H_{n-1}
$$

Do mỗi $H_k$ trực giao nên:

$$
Q^TQ = I
$$

## 5. Liên hệ giữa lý thuyết và cài đặt

Trong chương trình:

- Không tạo toàn bộ ma trận Householder kích thước lớn.
- Chỉ lưu vector \(v\).
- Cập nhật trực tiếp các phần cần thiết của ma trận.

Điều này giúp:

- giảm bộ nhớ,
- tăng tốc độ tính toán,
- ổn định số tốt hơn.

Công thức cập nhật thường dùng:

$$
A \leftarrow A - 2v(v^TA)
$$

## 6. Ứng dụng QR trong nén dữ liệu

### 6.1 Ý tưởng

Nếu ma trận dữ liệu có hạng nhỏ:

$$
\operatorname{rank}(A) \ll \min(m,n)
$$

thì có thể xấp xỉ:

$$
A \approx A_k
$$

với \(k\) nhỏ hơn nhiều kích thước ban đầu.

### 6.2 Ma trận xấp xỉ hạng k

Sau khi phân tích:

$$
A = QR
$$

ta lấy:

- \(Q_k\): \(k\) cột đầu của \(Q\),
- \(R_k\): \(k\) hàng đầu của \(R\).

Khi đó:

$$
A_k = Q_kR_k
$$

là xấp xỉ hạng \(k\) của \(A\).

### 6.3 Ý nghĩa nén dữ liệu

Thay vì lưu toàn bộ ma trận \(A\):

$$
m \times n
$$

ta chỉ cần lưu:

$$
Q_k \in \mathbb{R}^{m \times k}
$$

$$
R_k \in \mathbb{R}^{k \times n}
$$

Dung lượng lưu trữ giảm đáng kể khi:

$$
k \ll \min(m,n)
$$

## 7. Đánh giá sai số bằng chuẩn Frobenius

### 7.1 Chuẩn Frobenius

Chuẩn Frobenius của ma trận \(A\):

$$
\|A\|_F =
\sqrt{
\sum_{i=1}^{m}
\sum_{j=1}^{n}
a_{ij}^2
}
$$

### 7.2 Sai số xấp xỉ

Sai số tuyệt đối:

$$
\|A - A_k\|_F
$$

Sai số tương đối:

$$
\varepsilon_k =
\frac{
\|A - A_k\|_F
}{
\|A\|_F
}
$$

Giá trị \(\varepsilon_k\) càng nhỏ thì xấp xỉ càng tốt.

## 8. Ưu điểm và nhược điểm của phương pháp Householder

### 8.1 Ưu điểm

- Ổn định số cao.
- Chính xác hơn Gram-Schmidt cổ điển.
- Phù hợp cho ma trận lớn.
- Tránh dùng ma trận nghịch đảo.
- Hiệu quả trong tính toán số.

### 8.2 Nhược điểm

- Khó cài đặt hơn Gram-Schmidt.
- Tốn nhiều phép tính phản xạ.
- Việc lưu trữ ma trận \(Q\) đầy đủ có thể tốn bộ nhớ.

## 9. Kết luận

Phân tích QR bằng phép phản xạ Householder là một phương pháp hiệu quả và ổn định để phân rã ma trận thực.

Phương pháp này:

- xây dựng ma trận trực giao \(Q\),
- tạo ma trận tam giác trên \(R\),
- hỗ trợ tốt cho các bài toán xấp xỉ ma trận và nén dữ liệu.

Ngoài ra, việc đánh giá sai số bằng chuẩn Frobenius cho phép kiểm tra chất lượng xấp xỉ của ma trận nén.