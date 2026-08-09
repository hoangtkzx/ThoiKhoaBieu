# Hướng Dẫn Quản Lý Phiên Bản Dự Án Với Git (Branching Strategy)

Tài liệu này hướng dẫn quy chuẩn phân loại nhánh và cách sử dụng Git để phát triển dự án an toàn.

---

## 1. Quy Định Đặt Tên Nhánh (Branch Convention)

- **`main`**: Nhánh chính của dự án. Luôn chứa mã nguồn hoạt động ổn định nhất (Production-ready). Không lập trình trực tiếp trên `main`.
- **`feature/<tên-tính-năng>`**: Nhánh phát triển tính năng mới.
  - Ví dụ: `git checkout -b feature/xuat-excel`, `git checkout -b feature/dark-mode`
- **`fix/<tên-lỗi>`**: Nhánh sửa lỗi / chỉnh sửa nhỏ.
  - Ví dụ: `git checkout -b fix/loi-hien-thi-tkb`, `git checkout -b fix/nut-xoa`

---

## 2. Quy Trình Làm Việc Chuẩn

### Bước 1: Từ nhánh `main`, tạo nhánh riêng cho công việc mới
- Nếu là tính năng mới:
  ```powershell
  git checkout main
  git checkout -b feature/tên-tính-năng
  ```
- Nếu là sửa lỗi:
  ```powershell
  git checkout main
  git checkout -b fix/tên-lỗi
  ```

### Bước 2: Thao tác lập trình và kiểm thử
Bạn tiến hành sửa file, chạy thử và kiểm tra kết quả như bình thường.

### Bước 3: Lưu lại mốc công việc (Commit)
```powershell
git add .
git commit -m "Ghi chú công việc vừa làm"
```

### Bước 4: Hợp nhất vào `main` khi tính năng/sửa lỗi đã hoàn thành
```powershell
git checkout main
git merge feature/tên-tính-năng
```
*(Nếu là nhánh `fix/` thì gõ `git merge fix/tên-lỗi`)*

---

## 3. Các Trường Hợp Khôi Phục Khi Gặp Lỗi

### Trường hợp A: Hủy bỏ các thay đổi chưa lưu
```powershell
git reset --hard
```

### Trường hợp B: Hủy bỏ hoàn toàn nhánh lỗi và quay về `main`
```powershell
git checkout main
```
Sau đó có thể xóa nhánh lỗi vừa thử nghiệm:
```powershell
git branch -D feature/tên-nhánh-lỗi
```

---

## 4. Bảng Tra Cứu Lệnh Git Nhanh (Cheatsheet)

| Thao tác | Câu lệnh |
| :--- | :--- |
| **Xem nhánh hiện tại** | `git branch` |
| **Xem trạng thái thay đổi** | `git status` |
| **Xem lịch sử commit** | `git log --oneline` |
| **Tạo nhánh tính năng mới** | `git checkout -b feature/tên-tính-năng` |
| **Tạo nhánh sửa lỗi** | `git checkout -b fix/tên-lỗi` |
| **Quay về nhánh main** | `git checkout main` |
| **Hợp nhất nhánh vào main** | `git checkout main`<br>`git merge feature/tên-tính-năng` |
| **Hủy toàn bộ sửa đổi chưa lưu** | `git reset --hard` |

---

> 💡 **Mẹo:** Luôn giữ nhánh `main` sạch sẽ và hoạt động tốt để có thể quay về bất cứ lúc nào.
