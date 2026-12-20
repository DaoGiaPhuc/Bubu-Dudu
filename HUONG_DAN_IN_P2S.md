# Hướng dẫn in Bubu & Dudu trên Bambu Lab P2S + 1 AMS 2 Pro (4 khay)

File `bubu_dudu_keychain.3mf` là project của **Bambu Studio**:

- Mỗi bé là **một object duy nhất**, gồm nhiều part (thân + trang phục). Vì vậy Bambu Studio
  không thể tách nhân vật và trang phục ra hai chỗ khác nhau trên bàn in. Đừng dùng
  "Tách thành object" (Split to objects) cho file này.
- Mắt, má, miệng, tai, bàn chân... được **tô màu sẵn** trên thân (paint), lấy từ file Ref gốc.
- **Trang phục được may đo theo thân (v4):** áo, tay áo, cổ áo, thắt lưng, gấu áo, mũ và băng đô
  được dựng lại bám sát bề mặt thân (cách thân khoảng 0,9 mm), nên không có khe hở hay chỗ lệch.
  Túi đeo chéo, quai đeo và búp bê cũ (bị áo che, làm áo cộm lên) đã được xóa khỏi thân.
  Mũ Bubu là một khối liền (đuôi mũ rủ, chỉ lộ một tai đen như ảnh mẫu). Đuôi của cả hai bé
  lòi ra sau quần. Dây đèn của Dudu được kéo sát vào áo và dính liền với áo để in chắc.
- **Chỉnh sửa v5:** mắt, miệng, má của cả hai bé được làm **phẳng, nằm gọn trong khuôn đầu**
  (không lồi, không bọng mắt; màu vẫn được tô sẵn). Đầu Bubu được dời cho thẳng hàng với thân nên
  khóa thắt lưng và nút áo nằm đúng giữa (cả Dudu cũng vậy). Mũ Bubu giữ nguyên kiểu cũ, chỉ xoá
  nếp gấp xéo. Gạc Dudu mọc ra từ băng đô xanh. Đầu Dudu tròn đầy ra phía sau giống Bubu. Dây đèn
  có thêm bóng **vàng** ở hai đầu dây.
- **Chỉnh sửa v5.2:** phần tô màu mặt được dựng lại cho **kín và sắc nét**. Mắt và má là hình elip
  đặc, miệng giữ đúng thiết kế nhưng viền mượt, không còn chấm trắng sót hay răng cưa theo tam giác.
  Lưới được cắt đúng theo đường viền nên ranh giới màu khi in là đường cong liền. Mặt trên mũ Bubu
  được làm mượt thêm (hết các vết lõm nhỏ), vẫn giữ nguyên dáng mũ và đuôi mũ.
- **Chỉnh sửa v5.4 (móc treo):** khuyên tròn dạng dây được thay bằng **tai treo đặc** (bản dày 4,6 mm,
  rộng 10 mm, lỗ 4,5 mm). Chân tai loe rộng ôm theo mặt mũ/đầu và cắm sâu 2,5 mm vào trong, tiết diện
  ở lớp yếu nhất khoảng 65–73 mm² (gấp khoảng 6 lần khuyên cũ) nên rất khó gãy hay bung ra. Tai vẫn đặt
  ngay trên tâm đầu để móc khoá treo thẳng. Bubu cao 79,4 mm, Dudu 72,9 mm.
- **Chỉnh sửa v5.3:** gạc Dudu được đặt **đúng giữa bề rộng băng đô** và cắm sâu vào băng (không
  còn chìa ra mép). Móc treo được dời **ngay trên tâm đầu** nên khi treo gần như thẳng đứng
  (lệch khoảng 1–2°, trước đây 6–9°).
- **Bàn in 1 = Bubu**, **Bàn in 2 = Dudu**. Lệnh dừng (Pause) để đổi cuộn đã đặt sẵn ở đúng lớp.
- Cài đặt riêng của từng object: lớp 0,16 mm, 3 vòng tường, support dạng tree (auto),
  đường nối (seam) dời ra sau lưng để không lộ trên mặt.

## 1. Danh sách filament trong project (theo thứ tự)

| # | Màu | Mã màu | Dùng cho |
|---|-----|--------|----------|
| 1 | Trắng | `#F7F7F5` | Thân Bubu, viền lông, cổ áo, nút áo |
| 2 | Xanh dương | `#1279BC` | Mũ, áo, băng đô |
| 3 | Đen | `#141414` | Mắt, tai Bubu, bàn chân Bubu, thắt lưng, móc khóa |
| 4 | Vàng | `#F2C12E` | Khóa thắt lưng của Bubu, bóng đèn vàng của Dudu |
| 5 | Hồng | `#F4B1A7` | Má và lưỡi Bubu |
| 6 | Nâu sáng | `#C37E5A` | Thân Dudu |
| 7 | Xanh lá | `#2F7D45` | Dây đèn |
| 8 | Cam | `#E9A450` | Má Dudu |
| 9 | Nâu đậm | `#6B4226` | Gạc và lòng tai Dudu |

Khi mở file: chọn máy **Bambu Lab P2S 0.4 nozzle** và profile **0.16mm High Quality @BBL P2S**.
**Giữ lớp 0,16 mm** (đã đặt sẵn trong từng object): các lệnh dừng được tính đúng theo lớp 0,16 mm.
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
| Khay 3 | **Vàng** | F4, F1 **và** F3 |
| Khay 4 | **Xanh lá** | F7, F8 **và** F9 |

Các lần dừng (máy tự dừng, thay cuộn rồi bấm Resume):

| Z (mm) | Thay cuộn |
|---|---|
| 8,84 | Khay 3: Vàng → **Trắng** (gấu áo; bóng vàng đã in xong) |
| 11,72 | Khay 3: Trắng → **Đen** (thắt lưng) |
| 15,88 | Khay 3: Đen → **Trắng** (cổ tay áo, nút, cổ áo, bóng đèn trắng) |
| 26,12 | Khay 3: Trắng → **Đen** (mắt, miệng, móc khóa) **và** Khay 4: Xanh lá → **Cam** (má). Thay cả hai rồi mới Resume |
| 45,96 | Khay 4: Cam → **Nâu đậm** (gạc, lòng tai) |

Đã mô phỏng từng lớp: mỗi lớp cần tối đa 4 màu và màu cần dùng luôn có sẵn trong khay.

**Màu bóng đèn với 4 khay:** bóng ở hai đầu dây rủ thấp (dưới 8,7 mm) in **vàng** (khay 3 bắt
đầu bằng cuộn vàng), bóng ở ngực/vai in **trắng**, bóng nằm trên thắt lưng đen in **xanh dương**.
Ở độ cao thắt lưng, máy đã dùng đủ 4 màu (nâu, xanh, đen, xanh lá), nên:
- khóa thắt lưng của Dudu in **nâu sáng** (giống khóa đồng, nổi rõ trên thắt lưng đen);
- không thể có bóng đỏ/vàng ở giữa người nếu không thêm AMS.

Nếu sau này có thêm AMS thứ 2, chỉ cần đổi màu filament của các part `Khoa_that_lung` và
`Bong_den` trong Bambu Studio là in đúng 100% màu.

## 4. Mẹo

- Lúc máy đang dừng, khay cần đổi không nạp filament vào đầu in nên có thể rút cuộn ra.
  Nếu dùng cuộn không có RFID, hãy chọn lại loại PLA và màu cho khay đó trên màn hình máy.
- Hai đầu dây đèn của Dudu rủ ra ngoài đế, nên cần support dạng tree (đã bật sẵn).
- Ảnh xem trước nằm trong thư mục `preview/` (ảnh render từ chính file 3MF, mọi góc).
- Mã nguồn tạo file nằm trong thư mục `tools/` (đọc màu từ các file Ref, làm sạch thân, may trang phục theo thân, dựng project Bambu, mô phỏng từng lớp).
