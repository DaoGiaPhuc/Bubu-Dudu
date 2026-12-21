# Bubu & Dudu – BẢN TO ×1,5 – bản TIẾT KIỆM 4 màu (nhánh `save`)

> **Nhánh `save`** = nhánh `big` (thiết kế, kích thước, đế tháo lắp giữ nguyên), với 3 thay đổi:
> 1. **Bỏ dây đèn** của Dudu.
> 2. Chỉ dùng **4 cuộn đang có trong máy**: 1 Trắng (kem), 2 Xanh dương, 3 Đen, 4 Vàng (Generic PETG).
>    Những phần trước đây cần màu khác (nâu, nâu đậm, hồng, cam) **in trắng rồi tô tay**.
> 3. **Không còn lệnh dừng thay cuộn**, và **2 bé + 2 đế in chung 1 bàn**.
>
> Muốn bản đủ 9 màu thì dùng nhánh `big` (bản to) hoặc `main` (bản móc khoá nhỏ).

Thành phẩm: **`bubu_dudu_keychain.3mf`** (project Bambu Studio, 1 bàn in).
Hướng dẫn chi tiết, kể cả cách tô màu: **[`HUONG_DAN_IN_P2S.md`](HUONG_DAN_IN_P2S.md)**.

![Bàn in](preview/anh_ban_in.png)

| Bubu khi in xong (mọi góc) | Dudu khi in xong (mọi góc) |
|---|---|
| ![Bubu](preview/sheet_bubu_goc.png) | ![Dudu](preview/sheet_dudu_goc.png) |

| Bubu sau khi tô (màu đích) | Dudu sau khi tô (màu đích, ảnh cũ còn dây đèn) |
|---|---|
| ![Bubu màu đích](preview/mau_to_bubu.png) | ![Dudu màu đích](preview/mau_to_dudu.png) |

## Bảng màu và chỗ cần tô

| Khay AMS | Màu | In ra những phần |
|---|---|---|
| 1 | Trắng / kem | Thân Bubu, cổ áo, viền lông, nút, gấu áo, cổ tay áo, **và mọi phần sẽ tô tay** |
| 2 | Xanh dương | Áo, mũ Bubu, băng đô Dudu |
| 3 | Đen | Mắt, miệng, tai Bubu, chân Bubu, thắt lưng, móc treo, 2 đế |
| 4 | Vàng | Khoá thắt lưng Bubu |

| Bé | Tô tay | Màu |
|---|---|---|
| Dudu | Toàn bộ da (đầu, mặt trừ mắt/miệng, tai, tay, chân) | Nâu sáng `#C37E5A` |
| Dudu | Gạc, lòng tai | Nâu đậm `#6B4226` |
| Dudu | Má | Cam `#E9A450` |
| Dudu | Khoá thắt lưng | Nâu sáng hoặc đồng |
| Bubu | Má, lưỡi | Hồng `#F4B1A7` |

Cách tô PETG cho bền (rửa, nhám 400–600, lót, acrylic, phủ bóng): xem mục 5 của hướng dẫn.

## Những điểm BẮT BUỘC chú ý khi in

1. Mở bằng **Bambu Studio** bản mới. Chọn:
   - máy **Bambu Lab P2S 0.4 nozzle**;
   - profile **0.16mm High Quality @BBL P2S**;
   - 4 filament theo đúng thứ tự Trắng, Xanh, Đen, Vàng (đúng như máy đang có).
2. Gán **F1 → khay 1, F2 → khay 2, F3 → khay 3, F4 → khay 4**.
3. **Không** dùng "Split to objects", **không** bật brim, **không** tắt support. Cài đặt riêng của từng object
   đã lưu sẵn (support tree, 3 vòng tường, infill 15 % / đế 20 %, seam sau lưng).
4. **Không xoá các part `..._trong_ao (bi che)`.** Đó là lõi thân nằm trong áo, in bằng màu áo để bớt đổi màu.
5. Bàn in sạch (lau cồn). Với PETG trên tấm PEI trơn, bôi một lớp keo mỏng.
6. Cuộn **Trắng cần còn ít nhất khoảng 450 g** (phần lớn nhựa xả rơi vào cuộn trắng). Nếu không đủ, in riêng
   từng bé (mục 3 của hướng dẫn).
7. Sau khi in:
   - bẻ tấm lót mỏng quanh chân;
   - gỡ support (không chạm lên mặt);
   - **tô màu**;
   - lắp đế: đặt lệch về phía mặt rồi đẩy lùi về sau tới khi chặt tay.

## Thông số

Đo bằng cách cắt lớp thật (PrusaSlicer, nạp **đúng bảng lượng xả của Bambu**, infill 15 % gyroid,
support tree, tháp lau). Bambu Studio xả vào máng thay vì tháp, nên số thật có thể lệch **±15–25 %**.
Số thời gian tính theo mô hình P2S (`tools/timeest.py`): 45–70 giây mỗi lần đổi màu. **Số chính xác: xem
Bambu Studio sau khi Slice.**

### Bản này (save, 4 màu, không dây đèn)

| Cách in | Lớp | Số lần đổi màu | Nhựa xả | Support | Thành phẩm | Tổng nhựa | Thời gian |
|---|---|---|---|---|---|---|---|
| **1 bàn: 2 bé + 2 đế (mặc định)** | **0,16** | **798** | **402 g** | 24 g | 160 g | **586 g** | **khoảng 19–25 h** |
| **1 bàn: 2 bé + 2 đế** | **0,24** | **534** | **262 g** | 25 g | 165 g | **454 g** | **khoảng 13–17 h** |
| 2 bàn riêng (Bubu + 2 đế / Dudu) | 0,16 | 591 + 420 = 1.011 | 297 + 222 = 519 g | 24 g | 160 g | 704 g | khoảng 12,5–17 h + 9–12 h |
| 2 bàn riêng | 0,24 | 397 + 277 = 674 | 196 + 145 = 341 g | 26 g | 167 g | 533 g | khoảng 8,5–11,5 h + 6–8 h |

Riêng từng bé (lớp 0,16 mm, không tính đế):

| | Số lần đổi màu | Nhựa xả | Support | Thành phẩm |
|---|---|---|---|---|
| Bubu | 575 | 289 g | 14 g | 79 g |
| Dudu | 420 | 222 g | 11 g | 60 g |
| 2 đế đen (in 1 màu) | 0 | 0 | 0 | 21–25 g |

Nhựa lấy ra từ từng cuộn, đã gồm nhựa xả (1 bàn):

| Lớp | Trắng | Xanh | Đen | Vàng |
|---|---|---|---|---|
| 0,16 mm | 378 g | 113 g | 81 g | 14 g |
| 0,24 mm | 284 g | 87 g | 73 g | 11 g |

### So với nhánh `big` (9 màu, có dây đèn), lớp 0,16 mm, đo cùng cách

| | `big` | `save` | Giảm |
|---|---|---|---|
| Bubu: số lần đổi màu / nhựa xả | 668 / 317 g | 575 / 289 g | -14 % / -9 % |
| Dudu: số lần đổi màu / nhựa xả | 811 / 338 g | 420 / 222 g | -48 % / -34 % |
| Cả bộ: nhựa xả | 655 g (2 bàn) | **402 g** (1 bàn) | **-39 %** |
| Cả bộ: nhựa xả, nếu in lớp 0,24 | – | **262 g** | **-60 %** |
| Thời gian cả bộ | khoảng 28–38 h, 6 lần dừng thay cuộn | **khoảng 19–25 h, không dừng** | khoảng -9 đến -13 h |

**Vì sao Bubu giảm ít:**
- Bubu vốn đã gần như chỉ có trắng, xanh, đen, vàng; bản này chỉ bỏ màu hồng ở má và lưỡi.
- Phần lớn số lần đổi màu của Bubu nằm ở mặt (đen trên trắng), áo (xanh, trắng) và thắt lưng (đen, vàng).
  Những chỗ đó vẫn phải in đúng màu.

**Vì sao Dudu giảm gần một nửa:**
- Dây đèn (xanh lá, vàng, trắng) đã bỏ.
- Thân nâu, gạc nâu đậm và má cam giờ in trắng, cùng màu với cổ áo và viền lông.

**Vẫn còn nhiều nhựa xả** (khoảng 2,5 lần nhựa thành phẩm ở lớp 0,16, khoảng 1,6 lần ở lớp 0,24). Lý do:
- mắt, miệng, áo, thắt lưng vẫn cần 3–4 màu trên cùng một lớp;
- mỗi lần đổi sang trắng sau màu đen hay xanh phải xả nhiều để trắng không bị ám.

Muốn giảm tiếp mà không phải dán ghép:
- **in lớp 0,24 mm** (giảm khoảng 1/3 nhựa xả và thời gian; sọc lớp rõ hơn);
- hạ hệ số xả trong *Flushing volumes* xuống khoảng 0,8, sau khi in thử một mẩu (trắng in sau đen có thể hơi
  ám).

## Kích thước (giữ nguyên bản `big`)

| | Bubu | Dudu |
|---|---|---|
| Thân chính (không tính tai treo, chỏm mũ, gạc), rộng × cao | 7,6 × 10,2 cm | 6,5 × 8,9 cm |
| Cao khi lắp đế / rộng nhất | 12,1 / 8,1 cm | 11,2 / 6,5 cm |
| Đế | Ø6,45 cm | Ø6,45 cm |

Dudu bỏ dây đèn nên bề rộng nhất chỉ còn khoảng 6,5 cm.

![Kích thước thật](preview/kich_thuoc_that.png)

## Tin nhắn gửi chị (copy là dùng được)

> Chị ơi, em làm lại file Bubu & Dudu bản to cho đúng 4 cuộn đang có trong máy (1 Trắng, 2 Xanh, 3 Đen,
> 4 Vàng) 🎄
> Chị đọc `README.md` rồi `HUONG_DAN_IN_P2S.md` ở nhánh `save`. File in là `bubu_dudu_keychain.3mf`, mở
> bằng Bambu Studio, chọn P2S 0.4, profile 0.16mm High Quality, gán F1–F4 vào khay 1–4.
> Bản này đã bỏ dây đèn, không phải dừng thay cuộn, 2 bé + 2 đế in chung 1 bàn, khoảng 19–25 tiếng (nếu
> chuyển lớp 0,24 thì khoảng 13–17 tiếng, tốn ít nhựa hơn). Cuộn trắng cần còn khoảng 450 g.
> Mấy chỗ màu nâu, hồng, cam máy in trắng, chị tô acrylic sau giúp em nha (chỗ nào tô gì em ghi trong mục 5
> của file hướng dẫn, có ảnh màu mẫu). Cảm ơn chị nhiều ❤️

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `bubu_dudu_keychain.3mf` | File in (1 bàn, 4 filament, không lệnh dừng) |
| `HUONG_DAN_IN_P2S.md` | Hướng dẫn in, gán khay, tô màu, lắp đế |
| `preview/` | Các nhóm ảnh: |
| | • bản in thật (in trắng, chưa tô) theo mọi góc: `*_front/left/right/back/f34L/f34R/b34/top`, `sheet_*_goc`; |
| | • cận cảnh: `*_cu_*`; |
| | • ảnh bàn in: `anh_ban_in`; |
| | • màu đích sau khi tô: `mau_to_*`, lấy từ bản đủ màu, còn dây đèn; |
| | • khoá đế: `sheet_de_thao_lap`; |
| | • kích thước thật: `kich_thuoc_that*`. |
| `Ref/` | File gốc dùng để lấy màu và hình |
| `tools/` | Mã nguồn. Bản này: `save4_build.py` (đổi màu, bỏ dây đèn, xếp 1 bàn) + `write3mf2.py` |
