# Bubu & Dudu – móc khoá Giáng Sinh in màu (Bambu Lab P2S + AMS 2 Pro)

Thành phẩm: **`bubu_dudu_keychain.3mf`** (project Bambu Studio, bản v5.7: thiết kế giữ nguyên như v5.6.2, chỉ tối ưu nhựa và thời gian).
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
| Số lần đổi màu (AMS tự đổi) | khoảng 480 | khoảng 555 |
| Thời gian chạy in (không tính đổi màu) | khoảng 1,5–2,5 h | khoảng 1–2 h |
| Thời gian đổi màu (45–70 giây/lần) | khoảng 6–9,5 h | khoảng 7–11 h |
| **Tổng** | **khoảng 7,5–11,5 giờ** | **khoảng 8–12,5 giờ** |
| Nhựa nằm trong sản phẩm | khoảng 50 g | khoảng 35 g |
| Nhựa xả bỏ khi đổi màu | khoảng 90–210 g | khoảng 100–240 g |

- **Hai bàn cộng lại khoảng 16–24 giờ**, tức khoảng một ngày máy chạy. Phần lớn thời gian là đổi màu, vì mặt,
  áo, thắt lưng và dây đèn có nhiều màu trên cùng một lớp.
- **Lượng nhựa xả bỏ nhiều hơn nhựa thành phẩm** (đây là đặc điểm chung của in nhiều màu với một đầu
  phun).
  - Mỗi cuộn nên còn ít nhất khoảng 150 g, nhất là **trắng, xanh dương, nâu sáng**.
  - Bản v5.7 đã tự giảm khoảng 90 lần đổi màu (xem mục *Tối ưu nhựa* bên dưới).
  - Nếu muốn giảm thêm: vào nút *Flushing volumes* và hạ hệ số xuống khoảng 0,8. Nên in thử một mẩu trước,
    vì xả ít quá thì phần trắng in ngay sau đen hay xanh có thể bị ám màu.
- **Thời điểm máy dừng chờ thay cuộn** (tính từ lúc bắt đầu in):

  | Bàn | Z dừng | Sau khoảng |
  |---|---|---|
  | Bàn 1 | 19,72 | 2–3,5 h |
  | Bàn 2 | 6,76 | 1–1,5 h |
  | Bàn 2 | 9,64 | 1,5–2 h |
  | Bàn 2 | 13,80 | 2,5–3,5 h |
  | Bàn 2 | 24,04 | 4–6 h |
  | Bàn 2 | 43,88 | 5,5–8 h |

- **Gợi ý lịch in:**
  - Bàn 1 bắt đầu vào buổi chiều. Thay cuộn 1 lần sau khoảng 2–3 giờ, rồi để máy chạy qua đêm.
  - Bàn 2 bắt đầu buổi sáng, vì cả 5 lần dừng rơi vào khoảng 8 giờ đầu.

## Vì sao không in 2 bé chung 1 bàn?

Đã tính thử theo từng lớp (`tools/combo.py`). Kết quả: **không in được**, và kể cả in được thì **cũng không
nhanh hơn**.

1. **Không đủ khay.**
   - Nếu in chung, **78 trong 483 lớp** cần 5–6 màu **cùng lúc**:
     - Z 2,9–5,2: giày + đế + chân;
     - Z 10,1–14,4: thắt lưng, khoá vàng, dây đèn;
     - Z 33,5–34,6 và 37,8: mặt;
     - Z 53,5–58,1: gạc nâu đậm + mũ.
   - AMS chỉ có 4 khay, mà máy chỉ dừng thay cuộn được **giữa hai lớp**, không thay được giữa một lớp.
   - Hai bé dùng 9 màu khác nhau ở những độ cao khác nhau, nên lịch thay cuộn của bé này phá lịch của bé kia.
2. **Đổi màu còn nhiều hơn.**
   - Giả sử có 2 AMS (8 khay): in chung cần khoảng **1.120 lần đổi màu**, in riêng chỉ khoảng **1.035 lần**.
   - In chung nhiều hơn khoảng 9 %, vì ở khoảng 190 lớp hai bé **không có màu nào chung** (ví dụ Bubu đang in
     trắng/xanh, Dudu đang in nâu/đen). Mỗi lớp như vậy phải đổi màu thêm một lần.
   - Thời gian chạy đầu in chỉ khoảng 1–2 giờ mỗi bàn; phần lớn thời gian là đổi màu. Vì vậy gộp bàn không
     tiết kiệm được gì đáng kể.
3. **Mẹo nếu muốn in nhiều bộ:**
   - Đặt **2–3 con cùng một nhân vật** trên một bàn (ví dụ 2 Bubu): các con dùng chung màu ở mọi lớp nên số
     lần đổi màu gần như không tăng, còn nhựa xả bỏ chia đều cho mỗi con.
   - Dùng *Arrange* và giữ nguyên lớp 0,16 mm.

## Tối ưu nhựa (v5.7)

Phần lớn nhựa bị bỏ đi là **nhựa xả khi đổi màu**, không phải nhựa trong sản phẩm. Vì vậy cách tiết kiệm
là **giảm số lần đổi màu** mà không đổi bề ngoài:

- **Lõi thân bị áo che được in bằng màu áo.** Trước đây, ở những lớp phần thân bị áo hay mũ che kín hoàn
  toàn, máy vẫn đổi sang màu da hay màu trắng chỉ để in lõi bên trong mà không ai nhìn thấy.
  - Nay những lớp đó được cắt thành part riêng, in bằng màu đang in ở lớp đó:
    - Bubu: trong mũ ở Z 49–51 và 57–59;
    - Dudu: trong áo ở Z 6,6–9 và 15–23.
  - Kết quả: **bớt khoảng 90 lần đổi màu (-8 %)**, nhanh hơn khoảng **1,2–1,8 giờ**, bớt khoảng **20–40 g nhựa
    xả**.
  - Đã so ảnh render trước và sau: **bên ngoài giống hệt nhau**. Có ảnh mặt cắt trong
    `preview/toi_uu_mat_cat_*.png`.
- **Xả vào lõi đế:** hai đế đen bật sẵn *Flush into objects' infill*, nên một phần nhựa xả được in vào lõi
  đế thay vì bỏ đi. Lõi đế đen che kín nên không lộ màu.
  - Không bật cho hai bé, vì lõi lẫn màu có thể ám qua lớp vỏ trắng.
- **Những gì không cắt được:**
  - Số lần đổi màu còn lại là bắt buộc để giữ đúng thiết kế: mặt, áo, thắt lưng và dây đèn có 3–4 màu trên
    cùng một lớp.
  - Muốn giảm mạnh hơn thì phải: thêm AMS thứ 2, hạ hệ số xả (in thử trước), hoặc in lớp 0,2 mm. Lớp 0,2 mm
    nhanh hơn khoảng 20 % nhưng các nét mặt sẽ thô hơn, nên không khuyên dùng.

## Tin nhắn gửi chị (copy là dùng được)

> Chị ơi, em gửi file in móc khoá Bubu & Dudu cho máy P2S nhà mình nha 🎄
> File là `bubu_dudu_keychain.3mf`, mở bằng Bambu Studio. Chị chọn máy P2S 0.4, profile 0.16mm High
> Quality, giữ nguyên lớp 0,16 và đủ 9 màu đúng thứ tự trong file.
> Có 2 bàn: bàn 1 là Bubu + 2 cái đế đen, bàn 2 là Dudu. Vì AMS chỉ có 4 khay nên máy sẽ tự dừng để chị thay
> cuộn: bàn 1 dừng 1 lần, bàn 2 dừng 5 lần. Bảng thay khay nào, cuộn gì em ghi trong file
> HUONG_DAN_IN_P2S.md, chị thay xong bấm Resume là được.
> Mỗi bàn chạy khoảng 8–12 tiếng (đổi màu nhiều nên lâu), xả bỏ khá nhiều nhựa, mỗi cuộn nên còn
> khoảng 150 g. Bàn 2 nên in từ sáng vì mấy lần dừng nằm trong khoảng 8 tiếng đầu.
> In xong chị bẻ tấm lót mỏng dưới chân, gỡ support, rồi đặt bé lên đế lệch về phía mặt một chút và đẩy lùi
> về sau tới khi chặt tay là khoá. Cảm ơn chị nhiều ❤️

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `bubu_dudu_keychain.3mf` | File in (2 bàn, 9 filament, lệnh dừng đặt sẵn) |
| `HUONG_DAN_IN_P2S.md` | Hướng dẫn in, gán khay AMS, thay cuộn, lắp đế |
| `preview/` | Ảnh render từ chính file 3MF: mọi góc, cận cảnh, mặt cắt khoá đế, ảnh QC |
| `preview/kich_thuoc_that_A4.pdf` | Bảng so kích thước thật với thước, thẻ ATM, pin AA. In A4 nằm ngang, chọn tỉ lệ 100 % |
| `Ref/` | File gốc dùng để lấy màu và hình |
| `tools/` | Mã nguồn dựng file và các script kiểm tra (`fix56.py`, `hidecol.py`, `audit*.py`, `timeest.py`, `combo.py`, …) |
