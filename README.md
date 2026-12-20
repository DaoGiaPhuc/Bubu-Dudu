# Bubu & Dudu – BẢN TO ×1,5 – tượng Giáng Sinh in màu (Bambu Lab P2S + AMS 2 Pro)

> **Đây là nhánh `big`:** cùng thiết kế với nhánh `main` (v5.7.1), **phóng to đều 1,5 lần** theo cả 3 chiều.
> Phần thân chính của cả hai bé **lớn hơn thẻ ngân hàng** (5,4 × 8,6 cm). Muốn bản móc khoá nhỏ thì dùng nhánh `main`.

Thành phẩm: **`bubu_dudu_keychain.3mf`** (project Bambu Studio, bản v5.7.1-TO: thiết kế giữ nguyên như nhánh main, phóng to ×1,5).
Hướng dẫn chi tiết từng bước nằm trong **[`HUONG_DAN_IN_P2S.md`](HUONG_DAN_IN_P2S.md)**.

![Ảnh xem trước 2 bàn in](preview/anh_ban_in.png)

| Bubu (mọi góc) | Dudu (mọi góc) |
|---|---|
| ![Bubu](preview/sheet_bubu_goc.png) | ![Dudu](preview/sheet_dudu_goc.png) |

## Trong file có gì

| Bàn in | Nội dung | Số lần dừng thay cuộn |
|---|---|---|
| **Bàn 1** | Bubu + **2 đế đen** (đế Bubu và đế Dudu) | 1 lần (Z 32,20) |
| **Bàn 2** | Dudu | 5 lần (Z 9,32 – 15,24 – 20,68 – 37,48 – 66,12) |

- Bubu cao khoảng **12,1 cm**, Dudu khoảng **11,2 cm** (khi đã lắp lên đế).
- Mỗi bé có **đế rời** Ø64,5 mm (dày 5,25 mm), cài vào chân bằng khoá **đuôi én côn**. Đẩy vào là tự khoá
  chặt, tháo ra được.
- Trên đầu có tai treo (lỗ hình giọt nước, Ø6,75 mm), treo được bằng dây hoặc móc to.

## Kích thước bản TO so với bản thường

| | Bản thường (`main`) | **Bản TO (`big`)** |
|---|---|---|
| Bubu: thân chính (không tính tai treo, chỏm mũ) rộng × cao | 5,0 × 6,8 cm | **7,6 × 10,2 cm** |
| Dudu: thân chính (không tính tai treo, gạc, dây đèn) rộng × cao | 4,3 × 5,9 cm | **6,5 × 8,9 cm** |
| Bubu cao khi lắp đế / rộng nhất | 8,1 / 5,4 cm | **12,1 / 8,1 cm** |
| Dudu cao khi lắp đế / rộng nhất | 7,4 / 5,0 cm | **11,2 / 7,5 cm** |
| Bề ngang bụng Bubu / Dudu | 3,2 / 3,1 cm | **4,8 / 4,7 cm** |
| Đế | Ø4,3 cm | **Ø6,45 cm** |
| Thẻ ngân hàng để so | 5,4 × 8,6 cm | 5,4 × 8,6 cm |

![Kích thước thật](preview/kich_thuoc_that.png)

Những gì được giữ nguyên (không phóng to) vì là thông số của máy in, không phải của hình:
- lớp in 0,16 mm (mọi mặt cắt màu, mọi lệnh dừng được tính lại cho đúng lưới lớp 0,16 mm của bản TO);
- khe hở lắp ghép của khoá đế, khe hở tấm lót in, độ dày tấm lót (0,52 mm), cầu bẻ 0,6 mm.

Nhờ vậy khoá đế vẫn khít như bản thường, chỉ dài và chắc hơn (ăn vào 12,0 mm với Bubu, 8,6 mm với Dudu,
so với 8,0 / 5,7 mm ở bản thường).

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
   cho tới khi được bấm Resume. Có những lần dừng phải thay **2 khay cùng lúc** (Dudu, Z 37,48).
7. **Bàn in sạch, không dính dầu tay** (lau cồn). Hai bé in đứng trên một **tấm lót mỏng** (thay cho brim),
   nên lớp đầu tiên phải bám chắc.
8. **Sau khi in:**
   - bẻ bỏ tấm lót quanh chân;
   - gỡ support (support chỉ nằm dưới cằm, gấu áo, khoá thắt lưng, tay/dây đèn, **không chạm lên mặt**);
   - gọt nhẹ miệng rãnh ở gót giày nếu trần cầu bị võng sợi.
9. **Lắp đế:**
   - đặt bé lệch về phía mặt khoảng 14 mm (Bubu) hoặc 10 mm (Dudu);
   - đẩy lùi về phía lưng tới khi **chặt tay**;
   - tháo thì đẩy ngược về phía mặt.

## Thời gian in và lượng nhựa (ước lượng)

Ước lượng bằng mô hình theo từng lớp (`tools/timeest.py`), chưa phải số liệu từ slicer. **Số chính xác
xem trong Bambu Studio sau khi bấm Slice.**

| | Bàn 1 – Bubu + 2 đế | Bàn 2 – Dudu |
|---|---|---|
| Số lớp (0,16 mm) | 725 | 665 |
| Số lần đổi màu (AMS tự đổi) | khoảng 720 | khoảng 835 |
| Thời gian chạy in (không tính đổi màu) | khoảng 4,8 h | khoảng 3,3 h |
| Thời gian đổi màu (45–70 giây/lần) | khoảng 9–14 h | khoảng 10,5–16 h |
| **Tổng** | **khoảng 14–19 giờ** | **khoảng 14–19,5 giờ** |
| Nhựa nằm trong sản phẩm | khoảng 150 g | khoảng 107 g |
| Nhựa xả bỏ khi đổi màu | khoảng 135–310 g | khoảng 155–360 g |

- **Hai bàn cộng lại khoảng 28–38 giờ** (bản thường khoảng 16–24 giờ). Phóng to 1,5 lần thì nhựa thành
  phẩm tăng khoảng 3,4 lần, nhưng thời gian chỉ tăng khoảng 1,6 lần, vì phần lớn thời gian vẫn là đổi màu
  (số lớp tăng 1,5 lần nên số lần đổi màu cũng tăng khoảng 1,5 lần).
- **Lượng nhựa xả bỏ nhiều hơn nhựa thành phẩm** (đây là đặc điểm chung của in nhiều màu với một đầu
  phun).
  - Mỗi cuộn nên còn ít nhất khoảng **300 g**, nhất là **trắng, xanh dương, nâu sáng** (bản TO dùng
    khoảng 75 g trắng + 70 g xanh cho Bubu, 70 g nâu sáng cho Dudu, chưa kể nhựa xả).
  - Bản v5.7 đã tự giảm khoảng 90 lần đổi màu (xem mục *Tối ưu nhựa* bên dưới).
  - Nếu muốn giảm thêm: vào nút *Flushing volumes* và hạ hệ số xuống khoảng 0,8. Nên in thử một mẩu trước,
    vì xả ít quá thì phần trắng in ngay sau đen hay xanh có thể bị ám màu.
- **Thời điểm máy dừng chờ thay cuộn** (tính từ lúc bắt đầu in):

  | Bàn | Z dừng | Sau khoảng |
  |---|---|---|
  | Bàn 1 | 32,20 | 4,3–5,8 h |
  | Bàn 2 | 9,32 | 1,3–2 h |
  | Bàn 2 | 15,24 | 2,4–3,5 h |
  | Bàn 2 | 20,68 | 3,8–5,5 h |
  | Bàn 2 | 37,48 | 6,5–9,5 h |
  | Bàn 2 | 66,12 | 9,2–13 h |

- **Gợi ý lịch in:**
  - Bàn 1 bắt đầu buổi sáng. Thay cuộn 1 lần vào khoảng trưa hoặc đầu giờ chiều, rồi để máy chạy tới
    đêm.
  - Bàn 2 bắt đầu **thật sớm** (khoảng 6–7 giờ sáng), vì 5 lần dừng trải dài khoảng 13 giờ đầu. Lần dừng
    cuối rơi vào khoảng chiều tối, sau đó máy chạy qua đêm.
  - Máy đứng chờ khi dừng nên lỡ một lúc cũng không hỏng bản in, chỉ chậm hơn.

## Vì sao không in 2 bé chung 1 bàn?

Đã tính thử theo từng lớp (`tools/combo.py`, số liệu dưới đây tính trên bản thường; bản TO cùng hình nên
kết luận giữ nguyên, và một bé TO đã gần kín bàn). Kết quả: **không in được**, và kể cả in được thì **cũng
không nhanh hơn**.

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
    - Bubu: trong mũ ở Z 73–77 và 85–89;
    - Dudu: trong áo ở Z 10–13,5 và 22–35.
  - Kết quả (đo trên bản thường): **bớt khoảng 90 lần đổi màu (-8 %)**, nhanh hơn khoảng **1,2–1,8 giờ**,
    bớt khoảng **20–40 g nhựa xả**. Ở bản TO, số lớp nhiều hơn 1,5 lần nên phần tiết kiệm cũng lớn hơn
    tương ứng.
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

> Chị ơi, em gửi file in tượng Bubu & Dudu **bản to** (cao khoảng 12 cm, to hơn thẻ ATM) cho máy P2S nhà mình nha 🎄
> Chị đọc `README.md` rồi `HUONG_DAN_IN_P2S.md` (nhánh `big`), file in là `bubu_dudu_keychain.3mf`, mở bằng
> Bambu Studio. Chị chọn máy P2S 0.4, profile 0.16mm High Quality, giữ nguyên lớp 0,16 và đủ 9 màu đúng
> thứ tự trong file.
> Có 2 bàn: bàn 1 là Bubu + 2 cái đế đen, bàn 2 là Dudu. Vì AMS chỉ có 4 khay nên máy sẽ tự dừng để chị thay
> cuộn: bàn 1 dừng 1 lần, bàn 2 dừng 5 lần. Bảng thay khay nào, cuộn gì em ghi trong file
> HUONG_DAN_IN_P2S.md, chị thay xong bấm Resume là được.
> Mỗi bàn chạy khoảng 14–19 tiếng (đổi màu nhiều nên lâu), xả bỏ khá nhiều nhựa, mỗi cuộn nên còn
> khoảng 300 g. Bàn 2 nên bắt đầu thật sớm vì mấy lần dừng nằm trong khoảng 13 tiếng đầu.
> In xong chị bẻ tấm lót mỏng dưới chân, gỡ support, rồi đặt bé lên đế lệch về phía mặt một chút và đẩy lùi
> về sau tới khi chặt tay là khoá. Cảm ơn chị nhiều ❤️

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `bubu_dudu_keychain.3mf` | File in (2 bàn, 9 filament, lệnh dừng đặt sẵn) |
| `HUONG_DAN_IN_P2S.md` | Hướng dẫn in, gán khay AMS, thay cuộn, lắp đế |
| `preview/` | Ảnh render từ chính file 3MF bản TO: mọi góc (`*_front/left/…`, `sheet_*_goc`), cận cảnh (`*_cu_*`), ảnh bàn in. Các ảnh `qc_*`, `sheet_*_closeup`, `sheet_de_thao_lap`, `lop_dau_tien`, `so_sanh_voi_anh_mau`, `toi_uu_*`, `vien_giay_truoc_sau` là của bản thường; bản TO giống hệt về hình, chỉ to hơn |
| `preview/kich_thuoc_that_A4.pdf` | Bảng so kích thước thật bản TO với thước và thẻ ngân hàng. In A4 nằm ngang, chọn tỉ lệ 100 % |
| `Ref/` | File gốc dùng để lấy màu và hình |
| `tools/` | Mã nguồn dựng file và các script kiểm tra (`fix56.py`, `hidecol.py`, `audit*.py`, `timeest.py`, `combo.py`, …). Bản TO: `big_run.sh` rồi `big_post.sh` (`SCALE=1.5`, `BELT_Z=20.35`); `sched.py` tự tính lại lịch dừng từ từng lớp, `toptrim.py` cắt chóp vụn 1 lớp |
