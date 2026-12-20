# Bubu & Dudu – móc khoá Giáng Sinh in màu (Bambu Lab P2S + AMS 2 Pro)

Thành phẩm: **`bubu_dudu_keychain.3mf`** (project Bambu Studio, bản v5.6.2).
Hướng dẫn chi tiết từng bước nằm trong **[`HUONG_DAN_IN_P2S.md`](HUONG_DAN_IN_P2S.md)**.

![Ảnh xem trước 2 bàn in](preview/anh_ban_in.png)

| Bubu (mọi góc) | Dudu (mọi góc) |
|---|---|
| ![Bubu](preview/sheet_bubu_goc.png) | ![Dudu](preview/sheet_dudu_goc.png) |

## Trong file có gì

| Bàn in | Nội dung | Số lần dừng thay cuộn |
|---|---|---|
| **Bàn 1** | Bubu + **2 đế đen** (đế Bubu và đế Dudu) | 1 lần (Z 19,72) |
| **Bàn 2** | Dudu | 5 lần (Z 6,76 – 9,64 – 13,80 – 24,04 – 43,88) |

- Bubu cao khoảng 80,8 mm, Dudu khoảng 74,4 mm (khi đã lắp lên đế).
- Mỗi bé có **đế rời** Ø43 mm, cài vào chân bằng khoá **đuôi én côn**. Đẩy vào là tự khoá chặt, tháo ra
  được.
- Trên đầu có tai treo móc khoá (lỗ hình giọt nước, Ø4,5 mm).

## Những điểm BẮT BUỘC chú ý khi in

1. **Mở bằng Bambu Studio bản mới** (có máy P2S). Chọn máy **Bambu Lab P2S 0.4 nozzle**, profile
   **0.16mm High Quality @BBL P2S**, filament PLA.
2. **Giữ nguyên lớp 0,16 mm.** Các lệnh dừng đổi cuộn được đặt đúng theo lớp 0,16 mm; đổi chiều cao lớp
   sẽ làm sai màu.
3. **Đủ 9 filament, đúng thứ tự:**

   | # | Màu |
   |---|---|
   | 1 | Trắng |
   | 2 | Xanh dương |
   | 3 | Đen |
   | 4 | Vàng |
   | 5 | Hồng |
   | 6 | Nâu sáng |
   | 7 | Xanh lá |
   | 8 | Cam |
   | 9 | Nâu đậm |

   Mỗi chi tiết đã gán sẵn số filament, nên đảo thứ tự là sai màu.
4. **Gán khay AMS theo bảng trong hướng dẫn** (mục 2 và 3). Chỉ có 4 khay cho 9 màu, nên có những khay được gán 2–3
   filament và **phải thay cuộn khi máy tự dừng**.
5. **Không** dùng "Split to objects", **không** bật brim, **không** tắt support. Cài đặt riêng của từng object
   đã lưu sẵn trong file:
   - support tree;
   - không đỡ cầu;
   - 3 vòng tường;
   - seam ở sau lưng.
6. **Khi máy dừng:** rút đúng cuộn ở đúng khay theo bảng, lắp cuộn mới rồi bấm **Resume**. Máy sẽ đứng chờ
   cho tới khi được bấm Resume. Có những lần dừng phải thay **2 khay cùng lúc** (Dudu, Z 24,04).
7. **Bàn in sạch, không dính dầu tay** (lau cồn). Hai bé in đứng trên một **tấm lót mỏng** (thay cho brim),
   nên lớp đầu tiên phải bám chắc.
8. **Sau khi in:**
   - bẻ bỏ tấm lót quanh chân;
   - gỡ support (support chỉ nằm dưới cằm, gấu áo, khoá thắt lưng, tay/dây đèn, **không chạm lên mặt**);
   - gọt nhẹ miệng rãnh ở gót giày nếu trần cầu bị võng sợi.
9. **Lắp đế:**
   - đặt bé lệch về phía mặt khoảng 10 mm (Bubu) hoặc 7 mm (Dudu);
   - đẩy lùi về phía lưng tới khi **chặt tay**;
   - tháo thì đẩy ngược về phía mặt.

## Thời gian in và lượng nhựa (ước lượng)

Ước lượng bằng mô hình theo từng lớp (`tools/timeest.py`), chưa phải số liệu từ slicer. **Số chính xác
xem trong Bambu Studio sau khi bấm Slice.**

| | Bàn 1 – Bubu + 2 đế | Bàn 2 – Dudu |
|---|---|---|
| Số lần đổi màu (AMS tự đổi) | khoảng 530 | khoảng 640 |
| Thời gian chạy in (không tính đổi màu) | khoảng 1,5–3 h | khoảng 1,2–2,5 h |
| Thời gian đổi màu (45–70 giây/lần) | khoảng 6,5–10 h | khoảng 8–12,5 h |
| **Tổng** | **khoảng 8–13 giờ** | **khoảng 9–15 giờ** |
| Nhựa nằm trong sản phẩm | khoảng 50 g | khoảng 35 g |
| Nhựa xả bỏ khi đổi màu | khoảng 100–230 g | khoảng 120–280 g |

- **Hai bàn cộng lại khoảng 17–28 giờ**, tức khoảng một ngày rưỡi máy chạy. Phần lớn thời gian là đổi màu, vì mặt,
  áo, thắt lưng và dây đèn có nhiều màu trên cùng một lớp.
- **Lượng nhựa xả bỏ nhiều hơn nhựa thành phẩm** (đây là đặc điểm chung của in nhiều màu với một đầu
  phun).
  - Mỗi cuộn nên còn ít nhất khoảng 150 g, nhất là **trắng, xanh dương, nâu sáng**.
  - Có thể giảm lượng xả: vào nút *Flushing volumes* để giảm hệ số, hoặc bật *Flush into objects' infill*
    trong cài đặt object. Đổi thì nên in thử, vì xả ít quá có thể làm màu trắng bị ám.
- **Thời điểm máy dừng chờ thay cuộn** (tính từ lúc bắt đầu in):

  | Bàn | Z dừng | Sau khoảng |
  |---|---|---|
  | Bàn 1 | 19,72 | 2–3,5 h |
  | Bàn 2 | 6,76 | 1–1,5 h |
  | Bàn 2 | 9,64 | 1,5–2,5 h |
  | Bàn 2 | 13,80 | 2,5–4 h |
  | Bàn 2 | 24,04 | 5–7,5 h |
  | Bàn 2 | 43,88 | 6–9,5 h |

- **Gợi ý lịch in:**
  - Bàn 1 bắt đầu vào buổi chiều. Thay cuộn 1 lần sau khoảng 2–3 giờ, rồi để máy chạy qua đêm.
  - Bàn 2 bắt đầu buổi sáng, vì cả 5 lần dừng rơi vào khoảng 9 giờ đầu.

## Tin nhắn gửi chị (copy là dùng được)

> Chị ơi, em gửi file in móc khoá Bubu & Dudu cho máy P2S nhà mình nha 🎄
> File là `bubu_dudu_keychain.3mf`, mở bằng Bambu Studio. Chị chọn máy P2S 0.4, profile 0.16mm High
> Quality, giữ nguyên lớp 0,16 và đủ 9 màu đúng thứ tự trong file.
> Có 2 bàn: bàn 1 là Bubu + 2 cái đế đen, bàn 2 là Dudu. Vì AMS chỉ có 4 khay nên máy sẽ tự dừng để chị thay
> cuộn: bàn 1 dừng 1 lần, bàn 2 dừng 5 lần. Bảng thay khay nào, cuộn gì em ghi trong file
> HUONG_DAN_IN_P2S.md, chị thay xong bấm Resume là được.
> Mỗi bàn chạy khoảng 8–15 tiếng (đổi màu nhiều nên lâu), xả bỏ khá nhiều nhựa, mỗi cuộn nên còn
> khoảng 150 g. Bàn 2 nên in từ sáng vì mấy lần dừng nằm trong khoảng 9 tiếng đầu.
> In xong chị bẻ tấm lót mỏng dưới chân, gỡ support, rồi đặt bé lên đế lệch về phía mặt một chút và đẩy lùi
> về sau tới khi chặt tay là khoá. Cảm ơn chị nhiều ❤️

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `bubu_dudu_keychain.3mf` | File in (2 bàn, 9 filament, lệnh dừng đặt sẵn) |
| `HUONG_DAN_IN_P2S.md` | Hướng dẫn in, gán khay AMS, thay cuộn, lắp đế |
| `preview/` | Ảnh render từ chính file 3MF: mọi góc, cận cảnh, mặt cắt khoá đế, ảnh QC |
| `Ref/` | File gốc dùng để lấy màu và hình |
| `tools/` | Mã nguồn dựng file và các script kiểm tra (`fix56.py`, `audit*.py`, `timeest.py`, …) |
