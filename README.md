# 🎮 Tetris – Python

Game Tetris cổ điển viết bằng Python sử dụng thư viện [pygame](https://www.pygame.org/), chạy hoàn toàn trên máy tính local.

---

## 📋 Yêu cầu hệ thống

- Python **3.7+**
- pip

---

## 🚀 Cài đặt & Chạy game

### 1. Clone hoặc tải về dự án

```bash
git clone <repo-url>
cd test-js
```

### 2. (Tuỳ chọn) Tạo môi trường ảo

```bash
python -m venv .venv
source .venv/bin/activate       # macOS / Linux
.venv\Scripts\activate          # Windows
```

### 3. Cài thư viện

```bash
pip install pygame
```

### 4. Chạy game

```bash
python main.py
```

---

## 🕹️ Hướng dẫn chơi

| Phím | Chức năng |
|------|-----------|
| `←` `→` | Di chuyển mảnh sang trái / phải |
| `↑` | Xoay mảnh (chiều kim đồng hồ) |
| `↓` | Rơi nhanh (soft drop) – +1 điểm/ô |
| `Space` | Rơi thẳng xuống (hard drop) – +2 điểm/ô |
| `P` | Tạm dừng / Tiếp tục |
| `R` | Bắt đầu lại |
| `Q` / `Esc` | Thoát game |

---

## 🧩 Các mảnh Tetromino

| Tên | Hình dạng | Màu sắc |
|-----|-----------|---------|
| **I** | ████ | Cyan |
| **O** | ██<br>██ | Vàng |
| **T** | ███<br> █ | Tím |
| **S** | &nbsp;██<br>██ | Xanh lá |
| **Z** | ██<br>&nbsp;██ | Đỏ |
| **J** | █<br>███ | Xanh dương |
| **L** | &nbsp;&nbsp;█<br>███ | Cam |

---

## 🏆 Cách tính điểm

| Số hàng xoá cùng lúc | Điểm cơ bản | Công thức |
|----------------------|-------------|-----------|
| 1 hàng (Single) | 100 | 100 × Level |
| 2 hàng (Double) | 300 | 300 × Level |
| 3 hàng (Triple) | 500 | 500 × Level |
| 4 hàng (Tetris!) | 800 | 800 × Level |
| Soft drop | +1 | +1 điểm/ô |
| Hard drop | +2 | +2 điểm/ô |

> **Level** tăng sau mỗi **10 hàng** bị xoá. Level cao hơn = mảnh rơi nhanh hơn và điểm nhân cao hơn.

---

## ✨ Tính năng

- ✅ 7 loại mảnh Tetromino đầy đủ với màu sắc riêng biệt
- ✅ **Ghost piece** – bóng mờ hiển thị nơi mảnh sẽ đáp xuống
- ✅ **Wall kick** – tự điều chỉnh vị trí khi xoay gần tường
- ✅ Hệ thống **Level** – tốc độ tăng dần theo số hàng đã xoá
- ✅ Hiển thị **mảnh tiếp theo** (Next piece)
- ✅ Bảng điểm: Score, Lines, Level theo thời gian thực
- ✅ Màn hình **Tạm dừng** (Pause) và **Game Over**
- ✅ Chơi lại ngay lập tức mà không cần khởi động lại

---

## 📁 Cấu trúc dự án

```
test-js/
├── main.py      # Toàn bộ source code game
└── README.md    # Tài liệu này
```

---

## 🛠️ Công nghệ sử dụng

- **Python 3** – ngôn ngữ lập trình chính
- **pygame** – thư viện đồ hoạ và xử lý sự kiện

---

## 📄 Giấy phép

Dự án này được phân phối theo giấy phép [MIT](https://opensource.org/licenses/MIT). Tự do sử dụng, chỉnh sửa và phân phối.

