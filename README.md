# 📅 Thời Khóa Biểu Tuần & Quản Lý Hạn Chót (Smart Weekly Schedule & Deadline Manager)

<p align="center">
  <img src="https://img.shields.io/badge/Version-v1.1.0-rose?style=for-the-badge&logo=git&logoColor=white" alt="Version">
  <img src="https://img.shields.io/badge/Status-STABLE-emerald?style=for-the-badge&logo=check-circle&logoColor=white" alt="Status">
  <img src="https://img.shields.io/badge/React-18-sky?style=for-the-badge&logo=react&logoColor=white" alt="React">
  <img src="https://img.shields.io/badge/Tailwind_CSS-3.0-indigo?style=for-the-badge&logo=tailwindcss&logoColor=white" alt="Tailwind CSS">
  <img src="https://img.shields.io/badge/Python-3.x-amber?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License">
</p>

> 🚀 **Ứng dụng quản lý thời khóa biểu học tập hiện đại, theo dõi bài kiểm tra, đếm ngược hạn chót (Deadline) & danh sách việc cần làm (To-Do List) thông minh.**

---

## ✨ Tính Năng Nổi Bật

### 1. 📊 4 Chế Độ Xem Linh Hoạt (Multi-View Switcher)
- **Lưới Tuần (Weekly Grid)**: Hiển thị trực quan toàn bộ các buổi học trong tuần từ 7:00 đến 22:00.
- **Danh Sách (Agenda List)**: Liệt kê các buổi học phân nhóm theo từng Thứ trong tuần.
- **Hạn Chót & To-Do List (Deadline Manager)**: Quản lý tập trung bài kiểm tra từ lịch học và việc cần làm cá nhân.
- **Thống Kê (Analytics)**: Biểu đồ phân bổ thời gian học theo môn và danh sách bài kiểm tra.

### 2. ⚡ Vạch Thời Gian Thực Phát Sáng (Live Time Line Indicator)
- Tự động cập nhật vị trí theo thời gian thực (mỗi 15 giây).
- Hiển thị badge thời gian nổi & tia vạch Neon phát sáng **chỉ nằm trong cột ngày Hôm Nay**.
- Tự động cuộn góc nhìn tới đúng khung giờ hiện tại khi mở ứng dụng.

### 3. 🎨 Chọn Màu Sắc Môn Học Tự Do (Custom Color Swatches)
- Bỏ hoàn toàn giá trị hardcode! Người dùng tự do nhập tên môn/nhãn môn học.
- Lựa chọn 8 tông màu đại diện sắc nét: **Emerald (Xanh lá)**, **Sky (Xanh dương)**, **Amber (Vàng cam)**, **Red (Đỏ)**, **Purple (Tím)**, **Pink (Hồng)**, **Indigo (Tím chàm)**, **Teal (Xanh ngọc)**.

### 4. ⏳ Bộ Chọn Giờ Học Thông Minh (Smart Time Selector)
- **Auto-Swap Logic**: Nếu chọn giờ kết thúc nhỏ hơn giờ bắt đầu (ví dụ: bắt đầu 8:00, kết thúc 7:00), hệ thống tự động đảo lại thành 7:00 – 8:00.
- **Nút tăng nhanh thời lượng**: Chọn nhanh độ dài buổi học `+1h`, `+2h`, `+3h`, `+4h` chỉ với 1 cú click.
- **Live Duration Badge**: Badge đếm thời lượng thực tế tính theo giờ (`⏱️ Thời lượng: 2.0h`).

### 5. 🎯 Quản Lý Hạn Chót & Việc Cần Làm (Deadline & To-Do Manager)
- **Nearest Deadline Banner**: Banner cảnh báo deadline gần tới nhất nổi bật ngay trên Dashboard.
- **Đếm ngược thời gian thông minh**: Phân loại mức độ khẩn cấp (`Quá hạn X ngày`, `Hạn chót HÔM NAY!`, `Hạn chót Ngày Mai`, `Còn X ngày`).
- **Lưu trữ độc lập**: Danh sách việc cá nhân được tự động đồng bộ vào file `todos.json`.

### 6. 🛡️ Quản Lý Phiên Bản & Sao Lưu Dữ Liệu 1-Click (Versioning & Data Backup)
- **Version Badge (`v1.1.0`)**: Click vào nhãn phiên bản trên Header để mở Modal Lịch sử cập nhật (Changelog).
- **Sao lưu & Khôi phục**: Nút **"Tải Bản Sao Lưu Dự Phòng"** xuất toàn bộ lịch học và to-do ra file JSON backup; nút **"Khôi Phục Dữ Liệu"** nhập lại dữ liệu an toàn 100%.

---

## 🛠️ Công Nghệ Sử Dụng (Tech Stack)

- **Frontend**: Single-file Web App (`TKB.html`) xây dựng trên React 18, Babel Standalone, Tailwind CSS CDN, Font Awesome 6, Plus Jakarta Sans font.
- **Backend / Local Server**: Python 3 (`server.py`) sử dụng `http.server` & `socketserver` cung cấp REST API đơn giản để lưu trữ file JSON.
- **Lưu Trữ Dữ Liệu (Storage Engine)**: 
  - File JSON cục bộ (`schedule.json`, `todos.json`) khi chạy qua máy chủ Python.
  - Tự động chuyển sang `localStorage` của trình duyệt nếu mở file HTML trực tiếp (`file://`).

---

## 🚀 Hướng Dẫn Cài Đặt & Sử Dụng

### Cách 1: Chạy qua Máy Chủ Python (Khuyên dùng - Tự động đồng bộ file JSON)

1. Tải hoặc Clone repository về máy:
   ```bash
   git clone https://github.com/hoangtkzx/ThoiKhoaBieu.git
   cd ThoiKhoaBieu
   ```

2. Khởi động máy chủ Python:
   ```bash
   python server.py
   ```

3. Máy chủ sẽ tự động mở trình duyệt tại địa chỉ: **`http://localhost:8000/TKB.html`**

---

### Cách 2: Mở Trực Tiếp Trên Trình Duyệt (Chế độ tĩnh / Offline)

- Nhấp đôi vào file **`TKB.html`** để mở trên bất kỳ trình duyệt nào (Chrome, Edge, Firefox, Safari).
- Dữ liệu sẽ tự động lưu vào bộ nhớ tạm `localStorage` của trình duyệt.

---

## 📁 Cấu Trúc Thư Mục Dự Án (Project Structure)

```text
ThoiKhoaBieu/
├── TKB.html              # Giao diện chính React App (Single-file Component)
├── server.py             # Máy chủ Python local & REST API sync JSON
├── schedule.json         # File dữ liệu thời khóa biểu & lịch kiểm tra
├── todos.json            # File dữ liệu danh sách việc cần làm (To-Do)
├── .gitignore            # Khai báo bỏ qua các thư mục tạm / venv / system
└── README.md             # Tài liệu hướng dẫn dự án
```

---

## 🌿 Quy Trình Nhánh & Phiên Bản (Git Branching & Releases)

Dự án áp dụng mô hình phân nhánh chuẩn **Git Flow Lite**:

| Nhánh | Thẻ Tag | Mục Đích |
| :--- | :--- | :--- |
| **`main`** | `v1.0.0`, `v1.1.0` | **Production (Bản Chuẩn)**: Chứa mã nguồn đã được kiểm thử ổn định 100%. |
| **`develop`** | `v1.1.0-beta` | **Staging (Bản Thử Nghiệm)**: Tích hợp các tính năng mới để thử nghiệm trước khi merge sang `main`. |

Các lệnh khôi phục phiên bản cũ khi cần:
```bash
# Xem danh sách các phiên bản đã phát hành
git tag

# Chuyển về bản chuẩn v1.0.0
git checkout v1.0.0
```

---

## 📄 Giấy Phép (License)

Dự án được phân phối theo giấy phép **MIT License**. Bạn có thể tự do chỉnh sửa, phát triển và chia sẻ.

---

<p align="center">
  Phát triển với ❤️ bởi <b>Hoàng TKZX</b>
</p>
