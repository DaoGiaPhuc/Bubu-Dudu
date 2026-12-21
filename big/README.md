# Bubu & Dudu – BẢN TO ×1,5 – bản TIẾT KIỆM, 2 file 4 màu (thư mục `big/`)

> **Thư mục `big/`** = bản to ×1,5 của nhánh `big` (thiết kế, kích thước, đế tháo lắp giữ nguyên), với các thay đổi:
> 1. **Bỏ dây đèn** của Dudu.
> 2. **Tách 2 file, in 2 lần.** Mỗi file đúng 4 màu, khay 1–3 giữ nguyên, chỉ đổi cuộn ở khay 4:
>    - Bubu: Trắng, Xanh, Đen, **Hồng**;
>    - Dudu: Trắng, Xanh, Đen, **Nâu**.
> 3. **Không có lệnh dừng thay cuộn** trong lúc in.
> 4. Chỉ vài chi tiết nhỏ cần tô tay: khoá thắt lưng Bubu (vàng), má Dudu (cam), và nếu thích thì gạc, lòng tai
>    Dudu (nâu đậm).
>
> Bản móc khoá nhỏ đủ 9 màu nằm ở thư mục [`normal/`](../normal/). Bản to đủ 9 màu (có dây đèn) vẫn còn ở nhánh `big`.

| File | Nội dung | Khay 1 | Khay 2 | Khay 3 | Khay 4 |
|---|---|---|---|---|---|
| **`1_Bubu_trang-xanh-den-hong.3mf`** | Bubu + đế Bubu | Trắng | Xanh | Đen | **Hồng** |
| **`2_Dudu_trang-xanh-den-nau.3mf`** | Dudu + đế Dudu | Trắng | Xanh | Đen | **Nâu** |

Hướng dẫn chi tiết, kể cả cách tô màu: **[`HUONG_DAN_IN_P2S.md`](HUONG_DAN_IN_P2S.md)**.

![2 bàn in](preview/anh_ban_in.png)

| Bubu khi in xong (mọi góc) | Dudu khi in xong (mọi góc) |
|---|---|
| ![Bubu](preview/sheet_bubu_goc.png) | ![Dudu](preview/sheet_dudu_goc.png) |

## Chỗ cần tô tay

| Bé | Chỗ | Màu | |
|---|---|---|---|
| Bubu | Khoá thắt lưng (in trắng) | Vàng `#F2C12E` | nên tô |
| Dudu | Má (in nâu cùng mặt) | Cam `#E9A450` | nên tô |
| Dudu | Gạc, lòng tai | Nâu đậm `#6B4226` | tuỳ thích |
| Dudu | Khoá thắt lưng (in nâu, giống khoá đồng) | Đồng / vàng đồng | tuỳ thích |

Ảnh màu đích: `preview/mau_to_*.png` (bản đủ màu; Dudu trong ảnh còn dây đèn).
Cách tô PETG cho bền (nhám nhẹ, lót, acrylic, phủ bóng): xem mục 5 của hướng dẫn.

## Những điểm BẮT BUỘC chú ý khi in

1. Mở bằng **Bambu Studio** bản mới. Chọn máy **Bambu Lab P2S 0.4 nozzle** và profile
   **0.16mm High Quality @BBL P2S**.
2. Gán **F1 → khay 1, F2 → khay 2, F3 → khay 3, F4 → khay 4**. Khay 4 là **Hồng** khi in Bubu, **Nâu** khi in Dudu.
3. **Không** dùng "Split to objects", **không** bật brim, **không** tắt support. Cài đặt riêng từng object đã
   lưu sẵn:
   - support tree;
   - 3 vòng tường;
   - infill 15 % (đế 20 %);
   - seam sau lưng.
4. **Không xoá các part `..._trong_ao (bi che)`.** Đó là lõi thân nằm trong áo, in bằng màu áo để bớt đổi màu.
5. Bàn in sạch (lau cồn). Với PETG trên tấm PEI trơn, bôi một lớp keo mỏng.
6. Sau khi in:
   - bẻ tấm lót mỏng quanh chân;
   - gỡ support (không chạm lên mặt);
   - tô vài chi tiết;
   - lắp đế: đặt lệch về phía mặt rồi đẩy lùi về sau tới khi chặt tay.

## Thông số

### Cách đo

- Cắt lớp thật bằng PrusaSlicer, nạp **đúng bảng lượng xả của Bambu**, infill 15 % gyroid, support tree, tháp
  lau.
- Bambu Studio xả vào máng thay vì tháp, nên số thật có thể lệch **±15–25 %**.
- Thời gian là ước lượng theo mô hình P2S: thời gian chạy đầu in, cộng 45–70 giây cho mỗi lần đổi màu.
- **Số chính xác: xem Bambu Studio sau khi Slice.**

### Bản này (2 file, 4 màu mỗi file, không dây đèn)

| File | Lớp | Số lần đổi màu | Nhựa xả | Support | Thành phẩm | Tổng nhựa | Thời gian |
|---|---|---|---|---|---|---|---|
| Bubu + đế | **0,16** | 642 | 305 g | 14 g | 92 g | 411 g | khoảng 13–18 h |
| Dudu + đế | **0,16** | 486 | 227 g | 11 g | 70 g | 308 g | khoảng 10–13,5 h |
| **Cả bộ** | **0,16** | **1.128** | **532 g** | 25 g | 162 g | **719 g** | **khoảng 23–31,5 h** |
| Bubu + đế | 0,24 | 430 | 199 g | 15 g | 95 g | 308 g | khoảng 9–12 h |
| Dudu + đế | 0,24 | 326 | 150 g | 11 g | 74 g | 235 g | khoảng 7–9,5 h |
| **Cả bộ** | **0,24** | **756** | **349 g** | 26 g | 169 g | **543 g** | **khoảng 16–21,5 h** |

Nhựa lấy ra từ từng cuộn, đã gồm nhựa xả:

| Lớp | Lần in | Trắng | Xanh | Đen | Khay 4 |
|---|---|---|---|---|---|
| 0,16 | Bubu | 241 g | 100 g | 56 g | Hồng 14 g |
| 0,16 | Dudu | 49 g | 66 g | 44 g | Nâu 149 g |
| 0,24 | Bubu | 176 g | 75 g | 48 g | Hồng 11 g |
| 0,24 | Dudu | 35 g | 47 g | 37 g | Nâu 116 g |

### So sánh các phương án (cả bộ, lớp 0,16 mm, đo cùng cách)

| Phương án | Số lần đổi màu | Nhựa xả | Thời gian | Dừng thay cuộn | Tô tay |
|---|---|---|---|---|---|
| `big`: 9 màu, có dây đèn, 2 bàn | 1.479 | 655 g | khoảng 28–38 h | 6 lần | không |
| **Bản này: 2 file, 4 màu mỗi file** | **1.128** | **532 g (-19 %)** | **khoảng 23–31,5 h** | **không** | **vài chi tiết nhỏ** |
| Bản này, lớp 0,24 | 756 | 349 g (-47 %) | khoảng 16–21,5 h | không | vài chi tiết nhỏ |
| Bản tiết kiệm trước đó: 1 bàn, in trắng toàn bộ phần nâu/hồng | 798 | 402 g (-39 %) | khoảng 19–25 h | không | tô gần hết Dudu |

Bản trước (in trắng toàn bộ phần nâu/hồng) xả ít hơn khoảng 130 g. Nhưng khi đó phải tô **toàn bộ da Dudu**
và tô sát quanh mắt, miệng, rất khó đẹp. Bản này đổi khoảng 130 g nhựa xả lấy màu in sẵn sạch và đều.

**Màu khoá thắt lưng** được chọn theo số lần đổi màu đo thực tế:

| Bé | In trắng | In hồng | In nâu | Chọn |
|---|---|---|---|---|
| Bubu | 642 lần | 683 lần (+15 g xả) | – | **trắng**, tô vàng sau |
| Dudu | 519 lần (+20 g xả) | – | 486 lần | **nâu**, giống khoá đồng |

**Vẫn còn nhiều nhựa xả** (khoảng 3,3 lần nhựa thành phẩm ở lớp 0,16, khoảng 2 lần ở lớp 0,24). Lý do:
- mắt, miệng, áo, thắt lưng vẫn cần 3–4 màu trên cùng một lớp;
- mỗi lần đổi sang trắng sau màu đen hay xanh phải xả nhiều để trắng không bị ám.

Muốn giảm tiếp:
- **in lớp 0,24 mm** (giảm khoảng 1/3 nhựa xả và thời gian; sọc lớp rõ hơn);
- hạ hệ số xả trong *Flushing volumes* xuống khoảng 0,8, sau khi in thử một mẩu.

## Kích thước (giữ nguyên bản `big`)

| | Bubu | Dudu |
|---|---|---|
| Thân chính (không tính tai treo, chỏm mũ, gạc), rộng × cao | 7,6 × 10,2 cm | 6,5 × 8,9 cm |
| Cao khi lắp đế / rộng nhất | 12,1 / 8,1 cm | 11,2 / 6,5 cm |
| Đế | Ø6,45 cm | Ø6,45 cm |

Dudu bỏ dây đèn nên bề rộng nhất chỉ còn khoảng 6,5 cm.

![Kích thước thật](preview/kich_thuoc_that.png)

## Tin nhắn gửi chị (copy là dùng được)

> Chị ơi, em làm lại file Bubu & Dudu bản to, tách thành 2 file in 2 lần cho đỡ xả nhựa 🎄
> Chị đọc `README.md` rồi `HUONG_DAN_IN_P2S.md` trong thư mục `big` (nhánh `main`) nha.
> - Lần 1 in `1_Bubu_trang-xanh-den-hong.3mf`: khay 1 Trắng, 2 Xanh, 3 Đen, 4 **Hồng**.
> - Lần 2 in `2_Dudu_trang-xanh-den-nau.3mf`: giữ nguyên khay 1–3, khay 4 đổi sang **Nâu**.
>
> Mở bằng Bambu Studio, chọn P2S 0.4, profile 0.16mm High Quality, gán F1–F4 vào khay 1–4. Không phải dừng
> thay cuộn giữa chừng. Bubu khoảng 13–18 tiếng, Dudu khoảng 10–13,5 tiếng (nếu chuyển lớp 0,24 thì nhanh hơn
> khoảng 1/3 và đỡ tốn nhựa). Dây đèn em bỏ rồi.
> In xong chỉ cần tô vàng khoá thắt lưng Bubu và tô cam má Dudu (gạc tô nâu đậm nếu thích). Cách tô em ghi ở
> mục 5 file hướng dẫn. Cảm ơn chị nhiều ❤️

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `1_Bubu_trang-xanh-den-hong.3mf` | File in lần 1: Bubu + đế (4 filament, không lệnh dừng) |
| `2_Dudu_trang-xanh-den-nau.3mf` | File in lần 2: Dudu + đế (4 filament, không lệnh dừng) |
| `HUONG_DAN_IN_P2S.md` | Hướng dẫn in, gán khay, tô màu, lắp đế |
| `preview/` | Các nhóm ảnh: |
| | • bản in theo mọi góc: `*_front/left/right/back/f34L/f34R/b34/top`, `sheet_*_goc`; |
| | • cận cảnh: `*_cu_*`; |
| | • 2 bàn in: `anh_ban_in`; |
| | • màu đích sau khi tô: `mau_to_*` (bản đủ màu, còn dây đèn); |
| | • khoá đế: `sheet_de_thao_lap`; |
| | • kích thước thật: `kich_thuoc_that*`. |
| `Ref/` | File gốc dùng để lấy màu và hình |
| `tools/` | Mã nguồn. Bản này: `save5_build.py` (đổi màu, bỏ dây đèn, tách 2 file) + `write3mf2.py` |
