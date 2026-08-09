# Hướng Dẫn Quản Lý Phiên Bản Dự Án Với Git

Tài liệu này hướng dẫn cách sử dụng Git để phát triển tính năng mới an toàn, lưu các mốc làm việc ổn định và dễ dàng quay lại bản cũ nếu xảy ra lỗi.

---

## 1. Quy Trình Phát Triển Tính Năng Mới An Toàn

Khi bạn bắt đầu làm một tính năng mới (ví dụ: đổi giao diện, thêm bộ lọc, xuất Excel...):

### Bước 1: Tạo nhánh riêng cho tính năng mới
```powershell
git checkout -b feature/ten-tinh-nang-moi
```
> **Tác dụng:** Mọi thay đổi của bạn sẽ nằm trên nhánh mới này, hoàn toàn cách ly với bản gốc đang chạy tốt.

### Bước 2: Thao tác lập trình và kiểm thử
Bạn tiến hành sửa file, lưu dữ liệu và kiểm tra trên trình duyệt như bình thường.

### Bước 3: Lưu lại mốc công việc (Commit)
Khi hoàn thành một phần việc nhỏ hoặc xong tính năng:
```powershell
git add .
git commit -m "Mô tả ngắn gọn công việc vừa làm"
```

---

## 2. Các Trường Hợp Khôi Phục (Khi Phát Triển Bị Lỗi)

### Trường hợp A: Phát triển bị lỗi và muốn HỦY TOÀN BỘ thay đổi chưa lưu
Nếu bạn vừa sửa linh tinh làm hỏng giao diện/logic và muốn quay về mốc commit gần nhất ngay lập tức:
```powershell
git reset --hard
```

### Trường hợp B: Muốn HỦY NHÁNH LỖI và quay về bản gốc ban đầu (`v1.0-stable`)
Nếu tính năng mới làm thất bại hoàn toàn và bạn muốn bỏ nhánh đó đi:
1. Quay về mốc ban đầu:
   ```powershell
   git reset --hard 73876ae
   ```

---

## 3. Khi Tính Năng Mới Đã Chạy Tốt (Lưu Thành Bản Chính)

Khi tính năng mới đã hoàn tất và chạy ổn định:

1. Lưu mốc cuối cùng:
   ```powershell
   git add .
   git commit -m "Hoàn thiện tính năng XYZ thành công"
   ```

2. Tạo thẻ đánh dấu phiên bản mới (Ví dụ `v1.1`):
   ```powershell
   git tag -a v1.1 -m "Phiên bản v1.1 có thêm tính năng XYZ"
   ```

---

## 4. Bảng Tra Cứu Lệnh Git Nhanh (Cheatsheet)

| Thao tác | Câu lệnh |
| :--- | :--- |
| **Xem trạng thái các file** | `git status` |
| **Xem lịch sử các commit** | `git log --oneline` |
| **Lưu mốc làm việc hiện tại** | `git add .`<br>`git commit -m "Nội dung ghi chú"` |
| **Xóa bỏ mọi sửa đổi chưa commit (Reset)** | `git reset --hard` |
| **Xem danh sách nhánh** | `git branch` |
| **Tạo nhánh mới và chuyển sang** | `git checkout -b feature/tên-nhánh` |
| **Chuyển sang nhánh khác** | `git checkout tên-nhánh` |

---

> 💡 **Mẹo:** Trước khi bắt đầu làm bất cứ thay đổi lớn nào, hãy chạy `git status` để đảm bảo cây thư mục đang sạch sẽ (`working tree clean`).
