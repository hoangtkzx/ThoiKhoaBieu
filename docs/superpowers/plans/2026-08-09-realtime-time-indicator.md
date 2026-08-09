# Real-Time Time Indicator Line Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Hiển thị thanh phát sáng chỉ thời gian thực tế (Live Time Indicator Line) tự động cập nhật vị trí theo phút trên lưới Thời khóa biểu trong [TKB.html](file:///d:/L%E1%BB%8Bch/TKB.html).

**Architecture:** Sử dụng React `useState` + `useEffect` với `setInterval` 15s để tính toán vị trí `topPx` chính xác (dựa trên mốc 7:00 AM và chiều cao hàng 70px). Thêm thanh Neon phát sáng, Badge giờ số điện tử ở mốc giờ, Pulsing Dot ở cột Hôm Nay, và highlight mờ cho ô giờ hiện tại.

**Tech Stack:** React, Tailwind CSS, HTML5, JavaScript (ES6+).

## Global Constraints

- Không làm giật lag hay tính toán thừa khi cập nhật state thời gian.
- Xóa bỏ hiển thị khi giờ nằm ngoài khoảng 7:00 AM - 22:59 PM.
- Đảm bảo thanh `z-index: 25` nằm dưới popover tooltip nhưng đè lên nền grid.

---

### Task 1: Thêm State và Interval thời gian thực trong App()

**Files:**
- Modify: `d:\Lịch\TKB.html:120-135`

**Interfaces:**
- Consumes: React `useState`, `useEffect`
- Produces: `currentTime` state (`Date` object) cập nhật mỗi 15 giây.

- [ ] **Step 1: Khai báo state `currentTime`**
  ```javascript
  const [currentTime, setCurrentTime] = useState(new Date());
  ```

- [ ] **Step 2: Thêm `useEffect` để chạy `setInterval` cập nhật `currentTime`**
  ```javascript
  useEffect(() => {
      const timer = setInterval(() => {
          setCurrentTime(new Date());
      }, 15000);
      return () => clearInterval(timer);
  }, []);
  ```

- [ ] **Step 3: Commit**
  ```bash
  git add TKB.html
  git commit -m "feat: Khai báo currentTime state và interval cập nhật 15s trong TKB.html"
  ```

---

### Task 2: Thêm giao diện Thanh Neon phát sáng, Live Badge & Pulsing Dot vào Grid View

**Files:**
- Modify: `d:\Lịch\TKB.html:560-630`

**Interfaces:**
- Consumes: `currentTime`, `HOURS`, `DAYS`, `currentDayIndex`
- Produces: JSX rendering cho vạch phát sáng Neon, Live Badge bên trái, Pulsing Dot ở cột Hôm Nay, và Highlight row.

- [ ] **Step 1: Tính toán thông số vị trí của `currentTime`**
  ```javascript
  const currentHour = currentTime.getHours();
  const currentMinute = currentTime.getMinutes();
  const isWithinHours = currentHour >= 7 && currentHour <= 22;
  const timeTopPx = isWithinHours ? ((currentHour - 7) * 60 + currentMinute) * (68 / 60) : -1;
  const timeFormatted = `${String(currentHour).padStart(2, '0')}:${String(currentMinute).padStart(2, '0')}`;
  ```

- [ ] **Step 2: Áp dụng class Highlight cho ô giờ hiện tại**
  Thêm class `isCurrentHour ? 'bg-rose-950/20' : ''` cho ô giờ tương ứng.

- [ ] **Step 3: Chèn phần tử Thanh Neon, Live Badge và Pulsing Dot**
  ```html
  {isWithinHours && timeTopPx >= 0 && (
      <div 
          style={{ top: `${timeTopPx}px` }} 
          className="absolute left-0 right-0 z-20 pointer-events-none flex items-center">
          {/* Live Badge bên cột mốc giờ */}
          <div className="w-[80px] flex justify-end pr-2">
              <span className="bg-rose-600 text-white font-mono text-[10px] px-1.5 py-0.5 rounded-full font-bold shadow-md shadow-rose-900/60 flex items-center gap-1">
                  <span className="w-1.5 h-1.5 bg-white rounded-full animate-ping"></span>
                  {timeFormatted}
              </span>
          </div>
          {/* Vạch kẻ ngang phát sáng */}
          <div className="flex-1 relative h-[2px] bg-rose-500 shadow-[0_0_8px_#f43f5e,0_0_2px_#f43f5e]">
              {/* Pulsing Dot trên cột Hôm Nay */}
              <div 
                  style={{ left: `${(currentDayIndex / 7) * 100}%` }}
                  className="absolute -top-1 w-2.5 h-2.5 bg-rose-400 rounded-full shadow-[0_0_10px_#f43f5e] animate-pulse">
              </div>
          </div>
      </div>
  )}
  ```

- [ ] **Step 4: Kiểm tra và Commit**
  ```bash
  git add TKB.html
  git commit -m "feat: Hoàn thiện giao diện thanh phát sáng thời gian thực phát sáng trên TKB.html"
  ```
