# Thiết Kế Chức Năng Thanh Thời Gian Thực Phát Sáng (Real-time Time Indicator Line)

Document này mô tả chi tiết thiết kế và kiến trúc cho chức năng thanh chỉ giờ thời gian thực phát sáng (Option B) trên lưới Thời Khóa Biểu trong [TKB.html](file:///d:/L%E1%BB%8Bch/TKB.html).

---

## 1. Mục Tiêu & Yêu Cầu

- **Mục tiêu**: Hiển thị vị trí thời gian thực hiện tại trên lưới thời khóa biểu hàng tuần (Weekly Grid View).
- **Tính năng chính**:
  1. **Thanh Glow Neon phát sáng**: Đường kẻ ngang màu đỏ/rose neon (`shadow-[0_0_10px_rgba(244,63,94,0.8)]`) trải dài qua các cột ngày.
  2. **Badge giờ điện tử (Live Time Badge)**: Hiển thị thời gian thực tế dạng `HH:mm:ss` hoặc `HH:mm` ở cột mốc giờ bên trái.
  3. **Chấm tròn phát sáng (Pulsing Dot)**: Nằm ở vị trí giao nhau giữa vạch thời gian thực và cột của ngày Hôm Nay (`currentDayIndex`).
  4. **Highlight ô giờ hiện tại (Current Hour Row Tint)**: Ô giờ tương ứng với giờ hiện tại được phủ một lớp hiệu ứng sáng mờ nhẹ (`bg-rose-500/5` hoặc `bg-indigo-500/10`) để tăng tính nhận diện thị giác.
  5. **Cập nhật tự động (Real-time Interval)**: Cập nhật vị trí mỗi **10 - 30 giây** bằng React `useEffect` + `setInterval`.

---

## 2. Kiến Trúc & Tính Toán Vị Trí

### 2.1 Mốc giờ & Chiều cao ô Grid
- **Khung giờ**: 7:00 AM (7h) đến 22:00 PM (22h).
- **Chiều cao mỗi hàng giờ**: `ROW_HEIGHT = 70px`.
- **Mốc bắt đầu**: `START_HOUR = 7`.

### 2.2 Công thức vị trí Pixels
Cho `now = new Date()`:
- `currentHour = now.getHours()`
- `currentMinute = now.getMinutes()`
- `totalMinutesFromStart = (currentHour - START_HOUR) * 60 + currentMinute`
- `topPx = (totalMinutesFromStart / 60) * ROW_HEIGHT`

*Nếu `currentHour < 7` hoặc `currentHour >= 23`, thanh thời gian sẽ tự động ẩn để tránh tràn giao diện ngoài khung giờ.*

---

## 3. Thành Phần Giao Diện (UI Components)

### 3.1 Vạch Phát Sáng Neon
- CSS: `position: absolute; left: 0; right: 0; height: 2px; background: #f43f5e; box-shadow: 0 0 10px #f43f5e, 0 0 4px #f43f5e; z-index: 25; pointer-events: none;`

### 3.2 Badge Giờ Bên Trái
- Vị trí: Cột mốc giờ (`width: 80px`).
- Style: `bg-rose-600 text-white font-mono text-[10px] px-1.5 py-0.5 rounded-full font-bold shadow-md shadow-rose-900/50`.

### 3.3 Pulsing Dot Tại Cột Hôm Nay
- Vị trí: `left = 80px + (currentDayIndex * colWidth)`.
- Style: `w-3 h-3 bg-rose-500 rounded-full animate-ping absolute -top-1`.

### 3.4 Highlight Ô Giờ Hiện Tại
- Hàng có `hour === currentHour` được áp dụng class `bg-rose-950/20 border-l-2 border-rose-500/50`.

---

## 4. Kế Hoạch Kiểm Thử (Verification Plan)

1. Tải trang `TKB.html` và kiểm tra thanh thời gian nằm đúng vị trí giờ thực tế trên đĩa giờ.
2. Đợi 30 giây để xác nhận vị trí thanh thời gian tự động nhích xuống theo phút thực tế.
3. Kiểm tra ô giờ hiện tại có lớp tint mờ và chấm tròn phát sáng trên cột Hôm nay.
