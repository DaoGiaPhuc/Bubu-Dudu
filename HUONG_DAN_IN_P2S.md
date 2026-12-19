# Hướng dẫn in Bubu & Dudu trên Bambu Lab P2S + 1 AMS 2 Pro (4 khay)

File `bubu_dudu_keychain.3mf` là project của **Bambu Studio**:

- Mỗi bé là **một object duy nhất**, gồm nhiều part (thân + trang phục). Vì vậy Bambu Studio
  không thể tách nhân vật và trang phục ra hai chỗ khác nhau trên bàn in. Đừng dùng
  "Tách thành object" (Split to objects) cho file này.
- Mắt, má, miệng, tai, bàn chân... được **tô màu sẵn** trên thân (paint), lấy từ file Ref gốc.
- **Bàn in 1 = Bubu**, **Bàn in 2 = Dudu**. Lệnh dừng (Pause) để đổi cuộn đã đặt sẵn ở đúng lớp.
- Cài đặt riêng của từng object: lớp 0,16 mm, 3 vòng tường, support dạng tree (auto),
  đường nối (seam) dời ra sau lưng để không lộ trên mặt.

## 1. Danh sách filament trong project (theo thứ tự)

| # | Màu | Mã màu | Dùng cho |
|---|-----|--------|----------|
| 1 | Trắng | `#F7F7F5` | Thân Bubu, viền lông, cổ áo, nút áo |
| 2 | Xanh dương | `#1279BC` | Mũ, áo, băng đô |
| 3 | Đen | `#141414` | Mắt, tai Bubu, bàn chân Bubu, thắt lưng, móc khóa |
| 4 | Vàng | `#F2C12E` | Khóa thắt lưng của Bubu |
| 5 | Hồng | `#F4B1A7` | Má và lưỡi Bubu |
| 6 | Nâu sáng | `#C37E5A` | Thân Dudu |
| 7 | Xanh lá | `#2F7D45` | Dây đèn |
| 8 | Cam | `#E9A450` | Má Dudu |
| 9 | Nâu đậm | `#6B4226` | Gạc và lòng tai Dudu |

Khi mở file: chọn máy **Bambu Lab P2S 0.4 nozzle** và profile **0.16mm High Quality @BBL P2S**
(hoặc 0.20mm Standard nếu muốn in nhanh hơn; các lệnh dừng vẫn rơi đúng vùng an toàn).
Nếu Bambu Studio chưa tự tạo đủ 9 filament, bấm **+** ở mục Filament cho đủ 9 và đặt màu theo bảng trên.

## 2. Bàn in 1 – Bubu (đúng 100% màu, dừng 1 lần)

Gán khay AMS khi bấm *Print plate*:

| Khay AMS | Lúc bắt đầu | Gán filament |
|---|---|---|
| Khay 1 | Trắng | F1 |
| Khay 2 | Xanh dương | F2 |
| Khay 3 | Đen | F3 |
| Khay 4 | **Vàng** | F4 **và** F5 (gán cả hai vào khay 4) |

- **Dừng ở Z ≈ 22 mm**: rút cuộn Vàng ra khỏi khay 4, lắp cuộn **Hồng** vào rồi bấm Resume.
  Lúc dừng máy không dùng khay 4, nên rút cuộn ra an toàn.

## 3. Bàn in 2 – Dudu (dừng 5 lần)

| Khay AMS | Lúc bắt đầu | Gán filament |
|---|---|---|
| Khay 1 | Nâu sáng | F6 |
| Khay 2 | Xanh dương | F2 |
| Khay 3 | **Trắng** | F1 **và** F3 |
| Khay 4 | **Xanh lá** | F7, F8 **và** F9 |

Các lần dừng (máy tự dừng, thay cuộn rồi bấm Resume):

| Z (mm) | Thay cuộn |
|---|---|
| ≈ 11,7 | Khay 3: Trắng → **Đen** (thắt lưng) |
| ≈ 17,0 | Khay 3: Đen → **Trắng** (cổ áo, cổ tay áo) |
| ≈ 25,5 | Khay 4: Xanh lá → **Cam** (má) |
| ≈ 30,9 | Khay 3: Trắng → **Đen** (mắt, miệng, móc khóa) |
| ≈ 46,0 | Khay 4: Cam → **Nâu đậm** (gạc, lòng tai) |

**Thỏa hiệp do chỉ có 4 khay:** ở độ cao thắt lưng của Dudu, mẫu cần cùng lúc nâu, xanh,
trắng, đen, vàng, xanh lá và đỏ (7 màu). Vì vậy:
- khóa thắt lưng của Dudu in **màu đen** (khóa nổi lên trên thắt lưng nên vẫn thấy hình khóa);
- các bóng đèn in **trắng/xanh dương** thay cho đỏ/vàng.

Nếu sau này có thêm AMS thứ 2, chỉ cần đổi màu filament của các part `Khoa_that_lung` và
`Bong_den` trong Bambu Studio là in đúng 100% màu.

## 4. Mẹo

- Lúc máy đang dừng, khay cần đổi không nạp filament vào đầu in nên có thể rút cuộn ra.
  Nếu dùng cuộn không có RFID, hãy chọn lại loại PLA và màu cho khay đó trên màn hình máy.
- Ảnh xem trước nằm trong thư mục `preview/`.
- Mã nguồn tạo file nằm trong thư mục `tools/` (đọc màu từ các file Ref, dựng project Bambu, mô phỏng từng lớp).
