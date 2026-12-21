# Hướng dẫn in Bubu & Dudu BẢN TO – bản TIẾT KIỆM 4 màu (nhánh `save`)

Máy: Bambu Lab P2S + 1 AMS 2 Pro (4 khay), đúng 4 cuộn đang có trong máy.

> **Nhánh `save`:**
> - Giữ nguyên thiết kế, kích thước và đế tháo lắp của nhánh `big` (phóng to ×1,5).
> - **Bỏ dây đèn** của Dudu.
> - Chỉ dùng **4 màu đang có trong máy**: Trắng (kem), Xanh dương, Đen, Vàng.
> - Những phần trước đây cần màu khác (nâu, nâu đậm, hồng, cam) nay **in bằng nhựa trắng để tô màu
>   bằng tay** sau khi in. Danh sách chỗ cần tô ở mục 5.
> - **Không còn lệnh dừng thay cuộn.** Bỏ cuộn vào máy, bấm in và chờ xong.

File `bubu_dudu_keychain.3mf` là project của **Bambu Studio**:

- Mỗi bé là **một object duy nhất**, gồm thân + trang phục (nhiều part). Bambu Studio không thể để nhân vật
  một nơi, trang phục một nơi. **Đừng dùng "Split to objects".**
- Mắt, miệng và bàn chân đen được **tô màu sẵn** trên thân. Tai và móc treo đen là part riêng.
- Part nào cần tô tay thì tên part có ghi chú `(in trang - to ...)` để dễ nhận ra trong Bambu Studio:
  - `Dudu_than (in trang - to nau)`;
  - `Gac (in trang - to nau dam)`;
  - `Khoa_that_lung (in trang - to nau)` của Dudu.
- Các part `..._trong_ao (..., bi che)` là lõi thân nằm kín trong áo hay mũ. Chúng được in bằng màu đang in ở
  lớp đó để khỏi đổi màu vô ích. **Không xoá, không dời** các part này.

## 1. Filament và khay AMS

| Khay AMS | Filament trong file | Màu | Dùng cho |
|---|---|---|---|
| 1 | F1 | **Trắng / kem** | Thân Bubu; cổ áo, viền lông, nút, gấu áo, cổ tay áo; **toàn bộ phần sẽ tô tay** |
| 2 | F2 | **Xanh dương** | Áo, mũ Bubu, băng đô Dudu |
| 3 | F3 | **Đen** | Mắt, miệng, tai Bubu, bàn chân Bubu, thắt lưng, móc treo, 2 đế |
| 4 | F4 | **Vàng** | Khoá thắt lưng của Bubu |

- Gán đúng **F1 → khay 1, F2 → khay 2, F3 → khay 3, F4 → khay 4** khi bấm *Print plate*. Đây cũng là thứ tự
  4 cuộn đang nằm trong máy (theo ảnh chụp Bambu Studio).
- Không có lệnh dừng nào. Bubu dùng cả 4 khay; Dudu chỉ dùng khay 1, 2, 3.
- File **không kèm** cài đặt máy hay filament. Bambu Studio sẽ dùng profile P2S chính hãng và 4 filament
  **Generic PETG** đang chọn sẵn.

Khi mở file:
- máy **Bambu Lab P2S 0.4 nozzle**;
- profile **0.16mm High Quality @BBL P2S**;
- filament Generic PETG (hoặc PLA, nếu đổi cuộn).

## 2. Cài đặt đã lưu sẵn trong file

| | Hai bé | Hai đế |
|---|---|---|
| Lớp in | 0,16 mm | 0,16 mm |
| Vòng tường | 3 | 3 |
| Infill | 15 % | 20 % |
| Support | tree (auto), góc 30°, không đỡ cầu | không |
| Brim | tắt (đã có tấm lót in quanh chân) | tắt |
| Xả nhựa vào infill (*Flush into objects' infill*) | tắt (để lõi lẫn màu không ám ra vỏ trắng) | **bật**: một phần nhựa xả được in vào lõi đế đen |
| Seam | sau lưng | – |

- **Được phép đổi lớp in sang 0,20 hoặc 0,24 mm.** Bản này không còn lệnh dừng, nên đổi lớp không làm sai màu.
  - Lớp 0,24 mm bớt khoảng **1/3 số lần đổi màu, 1/3 nhựa xả và 1/3 thời gian**.
  - Đổi lại, sọc lớp thấy rõ hơn và viền mắt, miệng hơi thô hơn.
  - Đổi trong mục *Layer height* của từng object (hai bé và hai đế), vì giá trị 0,16 mm đã lưu riêng cho từng object.
- **PETG:**
  - lau bàn in bằng cồn;
  - với tấm PEI trơn nên bôi một lớp keo dán (glue stick) mỏng để PETG không dính chặt quá mà khó gỡ;
  - lấy bản in ra khi bàn đã nguội.

## 3. Bàn in: cả 2 bé + 2 đế trên **1 bàn**

| Bàn | Nội dung | Màu dùng | Dừng thay cuộn |
|---|---|---|---|
| **Bàn 1** (duy nhất) | Bubu + Dudu + 2 đế đen | Trắng, Xanh, Đen, Vàng | không |

- Bubu và Dudu cách nhau 14 mm, hai đế ở hàng trước.
- Cột bên phải để trống cho tháp lau (prime tower). Nếu Bambu Studio báo trùng chỗ, kéo tháp sang chỗ trống
  hoặc bấm *Arrange*.
- Đã mô phỏng từng lớp: mỗi lớp cần tối đa 4 màu, đều có sẵn trong 4 khay.

**Vì sao giờ in chung 1 bàn?** Bản 9 màu cũ không in chung được (thiếu khay, lịch thay cuộn của hai bé đá
nhau). Bản này cả hai bé chủ yếu dùng **chung** trắng, xanh, đen ở cùng độ cao, nên in chung **ít đổi màu
hơn** in riêng:
- bớt khoảng 21 % số lần đổi màu;
- bớt khoảng 22 % nhựa xả;
- nhanh hơn khoảng 3–4 giờ.

Số liệu ở `README.md`, mục *Thông số*.

**Muốn in riêng từng bé** (ví dụ để giảm rủi ro hỏng cả mẻ):
1. Thêm bàn mới (*Add plate*).
2. Kéo Dudu (và đế nếu muốn) sang bàn đó.

## 4. Sau khi in

1. **Bẻ tấm lót mỏng** quanh chân (cầu nối 0,6 mm, bẻ là rời). Gọt phần cầu còn sót ở mép đế giày cho phẳng.
2. **Gỡ support dạng tree.** Support chỉ nằm ở mặt dưới các chỗ nhô ra, **không chạm lên mặt**:
   - dưới cằm (đỡ trên cổ áo);
   - dưới gấu áo;
   - khoá thắt lưng;
   - quả bông đuôi mũ Bubu;
   - tay của Dudu;
   - khe giữa hai chân.

   PETG bám support chặt hơn PLA. Nên dùng kìm mũi nhọn, gỡ từ từ.
3. **Kiểm tra miệng rãnh dưới mỗi đế giày.** Nếu trần rãnh có sợi nhựa võng xuống, gọt nhẹ cho phẳng.

## 5. Tô màu bằng tay

Ảnh màu đích (bản đủ màu của nhánh `big`) để nhìn theo khi tô:
- `preview/mau_to_bubu.png` và `preview/mau_to_bubu_cancanh.png`;
- `preview/mau_to_dudu.png` và `preview/mau_to_dudu_cancanh.png`.

Trong các ảnh này Dudu vẫn còn dây đèn; bản in bây giờ không có.

| Bé | Chỗ cần tô | Màu | Mã màu gợi ý |
|---|---|---|---|
| Dudu | Toàn bộ da: đầu, mặt (trừ mắt và miệng đen), tai, tay, chân | Nâu sáng | `#C37E5A` |
| Dudu | Gạc trên băng đô; lòng tai | Nâu đậm | `#6B4226` |
| Dudu | Má (2 hình elip phẳng trên mặt) | Cam | `#E9A450` |
| Dudu | Khoá thắt lưng | Nâu sáng hoặc đồng / vàng đồng | `#C37E5A` |
| Bubu | Má (2 hình elip) và lưỡi | Hồng | `#F4B1A7` |

Mặt đã được làm **phẳng, nằm gọn trong khuôn đầu**, nên má và lưỡi **không có gờ hay viền nào** trên bản in
(cùng màu trắng với da). Nhìn ảnh màu đích để biết vị trí và kích thước:
- má nằm ngay dưới, hơi chếch ra ngoài mỗi mắt;
- lưỡi Bubu nằm trong miệng đen.

Có thể vẽ nhẹ đường viền bằng bút chì trước khi tô.

Cách tô nhựa **PETG** cho bền (PETG trơn, sơn khó bám hơn PLA):

1. Rửa bản in bằng nước xà phòng hoặc lau cồn để hết dầu tay. Để khô.
2. Chà nhẹ những chỗ cần tô bằng giấy nhám **400–600** cho mờ bề mặt. Không chà lên phần đen hay xanh.
3. Dán băng keo giấy (masking tape) che phần áo xanh và băng đô, nhất là khi tô thân Dudu.
4. Phủ một lớp **lót cho nhựa** (primer, loại xịt hoặc quét) mỏng lên vùng sẽ tô.
5. Tô **sơn acrylic** gốc nước, 2–3 lớp mỏng, đợi khô giữa các lớp.
   - Vùng nhỏ (má, lưỡi, lòng tai, viền quanh mắt) dùng cọ nét số 0 hoặc 00, hoặc **bút sơn acrylic** (kiểu
     Posca, đầu 0,7 mm).
   - Viền quanh mắt và miệng đen của Dudu: tô nâu sát mép bằng cọ nét. Nếu lem lên phần đen, chấm lại bằng
     bút sơn đen.
6. Xịt hoặc quét một lớp **phủ bóng trong (clear coat / varnish)** loại mờ hoặc bán mờ để sơn không trầy khi
   làm móc khoá.

Nên tô **trước khi lắp đế**. Có thể lắp tạm đế để làm tay cầm khi tô, rồi tháo ra nếu cần.

## 6. Lắp và tháo đế

Ray trên đế có đầu hẹp ở phía trước (phía mặt bé) và đầu rộng ở phía sau.

1. Xoay bé **cùng hướng với đế**: mặt bé quay về phía đầu hẹp của ray.
2. Đặt bé lên đế **lệch về phía trước (phía mặt) khoảng 14 mm (Bubu) / 10 mm (Dudu)**, sao cho gót giày nằm
   ngay trước đầu ray và miệng rãnh (mở ở gót) thẳng hàng với ray.
3. **Đẩy bé lùi về phía sau (phía lưng)** tới khi **chặt tay**. Lúc này bé đã khoá cứng.
4. **Tháo:** giữ đế, **đẩy bé về phía trước (phía mặt)** cho ray trượt ra, rồi nhấc lên.

Khoá ăn vào 12,0 mm ray (Bubu) / 8,6 mm (Dudu). Nếu quá chặt, chà nhẹ hai bên ray bằng giấy nhám 400.

## 7. Thời gian và nhựa

Số chi tiết ở `README.md`, mục *Thông số*. Tóm tắt cho **1 bàn (2 bé + 2 đế)**:

| | Lớp 0,16 mm (mặc định) | Lớp 0,24 mm |
|---|---|---|
| Số lần đổi màu | khoảng 800 | khoảng 530 |
| Tổng thời gian | khoảng 19–25 giờ | khoảng 13–17 giờ |
| Nhựa thành phẩm (2 bé + 2 đế) | khoảng 160 g | khoảng 165 g |
| Nhựa xả bỏ | khoảng 400 g | khoảng 260 g |
| Support (bỏ đi) | khoảng 24 g | khoảng 25 g |
| **Tổng nhựa kéo ra từ cuộn** | **khoảng 590 g** | **khoảng 455 g** |

Nhựa lấy từ từng cuộn (đã gồm nhựa xả), lớp 0,16 mm:

| Khay | Cuộn | Lượng |
|---|---|---|
| 1 | Trắng | khoảng 380 g |
| 2 | Xanh | khoảng 115 g |
| 3 | Đen | khoảng 80 g |
| 4 | Vàng | khoảng 15 g |

- Cuộn **Trắng nên còn ít nhất 450 g**. Nếu không đủ, in riêng từng bé (mục 3).
- Thời gian gồm khoảng 8 giờ chạy đầu in và 10,5–16,5 giờ đổi màu (45–70 giây mỗi lần). Nên bắt đầu buổi
  sáng để máy chạy qua đêm.
- Số chính xác: xem trong Bambu Studio sau khi bấm *Slice*.

## 8. Ghi chú kỹ thuật

- Sửa thêm so với nhánh `big`: ở đỉnh tai đen bên phải của Bubu có **một chấm xanh 1 lớp**.
  - Nguyên nhân: lõi thân trong mũ ở Z 85,80–86,60 được in xanh và lộ ra đúng chỗ tai.
  - Đã đổi đoạn lõi đó sang **đen**, trùng màu tai. Ảnh: `preview/bubu_cu_tai.png`.
- Đã bỏ khỏi Dudu:
  - dây đèn và các bóng đèn;
  - mấu chân dây đèn trên tấm lót;
  - đoạn thắt lưng thừa che trước khoá.
- Kiểm tra file:
  - 37 part đều kín nước, 0 lỗi lưới;
  - mô phỏng từng lớp: không lớp nào thiếu màu;
  - ảnh render mọi góc trong `preview/`.
- Mã nguồn dựng bản này: `tools/save4_build.py`.
