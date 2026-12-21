# Hướng dẫn in Bubu & Dudu BẢN TO – bản TIẾT KIỆM, 2 file 4 màu (thư mục `big/`)

Máy: Bambu Lab P2S + 1 AMS 2 Pro (4 khay).

> **Thư mục `big/`:**
> - Giữ nguyên thiết kế, kích thước và đế tháo lắp của nhánh `big` (phóng to ×1,5).
> - **Bỏ dây đèn** của Dudu.
> - **2 file, in 2 lần.** Mỗi file đúng 4 màu, khay 1–3 giữ nguyên, chỉ **đổi cuộn ở khay 4** giữa hai lần in:
>   - `1_Bubu_trang-xanh-den-hong.3mf`: Bubu + đế của Bubu;
>   - `2_Dudu_trang-xanh-den-nau.3mf`: Dudu + đế của Dudu.
> - **Không có lệnh dừng thay cuộn** trong lúc in.
> - Chỉ còn vài chi tiết nhỏ cần tô tay (mục 5).

Mỗi file là một project **Bambu Studio**:

- Mỗi bé là **một object duy nhất**, gồm thân + trang phục (nhiều part). Bambu Studio không thể để nhân vật
  một nơi, trang phục một nơi. **Đừng dùng "Split to objects".**
- Mắt, miệng, má, lưỡi và bàn chân được **tô màu sẵn** trên thân. Tai Bubu và móc treo đen là part riêng.
- Các part `..._trong_ao (..., bi che)` là lõi thân nằm kín trong áo hay mũ. Chúng in bằng màu đang in ở lớp
  đó để khỏi đổi màu vô ích. **Không xoá, không dời** các part này.

## 1. Filament và khay AMS

| Khay AMS | Lần 1 – Bubu | Lần 2 – Dudu |
|---|---|---|
| 1 | **Trắng / kem** | **Trắng / kem** |
| 2 | **Xanh dương** | **Xanh dương** |
| 3 | **Đen** | **Đen** |
| 4 | **Hồng** | **Nâu** (nâu sáng, kiểu `#C37E5A`) |

Gán **F1 → khay 1, F2 → khay 2, F3 → khay 3, F4 → khay 4** khi bấm *Print plate*. Sau lần in Bubu, chỉ cần
rút cuộn hồng ở khay 4 ra và lắp cuộn nâu vào.

| Màu | Bubu | Dudu |
|---|---|---|
| Trắng | Thân, viền lông mũ, quả bông mũ, cổ áo, nút, gấu áo, cổ tay áo, **khoá thắt lưng** (tô vàng sau) | Cổ áo, nút, gấu áo, cổ tay áo |
| Xanh | Áo, mũ | Áo, băng đô |
| Đen | Mắt, miệng, tai, bàn chân, thắt lưng, móc treo, đế | Mắt, miệng, thắt lưng, móc treo, đế |
| Hồng / Nâu | Má, lưỡi (hồng) | Toàn thân, tai, gạc, khoá thắt lưng (nâu) |

File **không kèm** cài đặt máy hay filament. Bambu Studio dùng profile P2S chính hãng và filament đang chọn
(Generic PETG). Khi mở file chọn:
- máy **Bambu Lab P2S 0.4 nozzle**;
- profile **0.16mm High Quality @BBL P2S**.

Nếu Bambu Studio vẫn hiện màu cũ (vàng) cho F4, bấm vào ô màu F4 và đổi thành hồng hoặc nâu cho dễ nhìn. Số
thứ tự mới là thứ quan trọng.

## 2. Cài đặt đã lưu sẵn trong file

| | Bé | Đế |
|---|---|---|
| Lớp in | 0,16 mm | 0,16 mm |
| Vòng tường | 3 | 3 |
| Infill | 15 % | 20 % |
| Support | tree (auto), góc 30°, không đỡ cầu | không |
| Brim | tắt (đã có tấm lót in quanh chân) | tắt |
| Xả nhựa vào infill (*Flush into objects' infill*) | tắt (để lõi lẫn màu không ám ra vỏ) | **bật**: một phần nhựa xả được in vào lõi đế đen |
| Seam | sau lưng | – |

- **Được phép đổi lớp in sang 0,20 hoặc 0,24 mm.** Bản này không có lệnh dừng, nên đổi lớp không làm sai màu.
  - Lớp 0,24 mm bớt khoảng **1/3 số lần đổi màu, 1/3 nhựa xả và 1/3 thời gian**.
  - Đổi lại, sọc lớp rõ hơn và viền mắt, miệng hơi thô hơn.
  - Đổi trong mục *Layer height* của **từng object** (bé và đế), vì 0,16 mm đã lưu riêng cho từng object.
- **PETG:**
  - lau bàn in bằng cồn;
  - với tấm PEI trơn nên bôi một lớp keo dán (glue stick) mỏng để PETG không dính chặt quá mà khó gỡ;
  - lấy bản in ra khi bàn đã nguội.
- Cột bên phải bàn in để trống cho tháp lau (prime tower). Nếu Bambu Studio báo trùng chỗ, kéo tháp sang chỗ
  trống hoặc bấm *Arrange*.

## 3. Thứ tự in

1. **Lần 1:** mở `1_Bubu_trang-xanh-den-hong.3mf`, khay 4 = **Hồng**, in.
2. **Lần 2:** mở `2_Dudu_trang-xanh-den-nau.3mf`, đổi khay 4 sang **Nâu**, in.

Hai lần in độc lập, in Dudu trước cũng được (khi đó khay 4 lắp nâu trước).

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

## 5. Tô màu bằng tay (chỉ vài chi tiết nhỏ)

Ảnh màu đích (bản đủ màu của nhánh `big`; Dudu trong ảnh còn dây đèn):
- `preview/mau_to_bubu.png`, `preview/mau_to_bubu_cancanh.png`;
- `preview/mau_to_dudu.png`, `preview/mau_to_dudu_cancanh.png`.

| Bé | Chỗ tô | Màu | Bắt buộc? |
|---|---|---|---|
| Bubu | Khoá thắt lưng (in trắng) | Vàng `#F2C12E` | Nên tô |
| Dudu | Má (2 hình elip ngay dưới, hơi chếch ra ngoài mỗi mắt) | Cam `#E9A450` | Nên tô |
| Dudu | Gạc | Nâu đậm `#6B4226` | Tuỳ thích; để nâu sáng vẫn đẹp |
| Dudu | Lòng tai | Nâu đậm `#6B4226` | Tuỳ thích |
| Dudu | Khoá thắt lưng (in nâu, giống khoá đồng) | Đồng / vàng đồng | Tuỳ thích |

Má Dudu in cùng màu nâu với mặt, nên không có viền nào trên bản in. Nhìn ảnh màu đích để lấy vị trí và kích
thước. Có thể vẽ nhẹ đường viền bằng bút chì trước khi tô.

Cách tô nhựa **PETG** cho bền (PETG trơn, sơn khó bám hơn PLA):

1. Rửa bản in bằng nước xà phòng hoặc lau cồn để hết dầu tay. Để khô.
2. Chà nhẹ đúng chỗ cần tô bằng giấy nhám **400–600** cho mờ bề mặt.
3. Phủ một lớp **lót cho nhựa** (primer) thật mỏng lên chỗ đó.
4. Tô **sơn acrylic** gốc nước, 2–3 lớp mỏng, đợi khô giữa các lớp.
   - Dùng cọ nét số 0 hoặc 00, hoặc **bút sơn acrylic** (kiểu Posca, đầu 0,7 mm).
   - Cam trên nền nâu cần 2–3 lớp mới tươi. Nếu muốn má thật sáng, tô 1 lớp trắng trước rồi tô cam.
5. Phủ một lớp **bóng trong (clear coat / varnish)** loại mờ hoặc bán mờ lên chỗ đã tô để không trầy khi làm
   móc khoá.

## 6. Lắp và tháo đế

Ray trên đế có đầu hẹp ở phía trước (phía mặt bé) và đầu rộng ở phía sau.

1. Xoay bé **cùng hướng với đế**: mặt bé quay về phía đầu hẹp của ray.
2. Đặt bé lên đế **lệch về phía trước (phía mặt) khoảng 14 mm (Bubu) / 10 mm (Dudu)**, sao cho gót giày nằm
   ngay trước đầu ray và miệng rãnh (mở ở gót) thẳng hàng với ray.
3. **Đẩy bé lùi về phía sau (phía lưng)** tới khi **chặt tay**. Lúc này bé đã khoá cứng.
4. **Tháo:** giữ đế, **đẩy bé về phía trước (phía mặt)** cho ray trượt ra, rồi nhấc lên.

Khoá ăn vào 12,0 mm ray (Bubu) / 8,6 mm (Dudu). Nếu quá chặt, chà nhẹ hai bên ray bằng giấy nhám 400.

## 7. Thời gian và nhựa

Số chi tiết ở `README.md`, mục *Thông số*. Tóm tắt ở lớp 0,16 mm (mặc định):

| | Lần 1 – Bubu + đế | Lần 2 – Dudu + đế |
|---|---|---|
| Số lần đổi màu | khoảng 640 | khoảng 490 |
| Thời gian | khoảng 13–18 giờ | khoảng 10–13,5 giờ |
| Nhựa thành phẩm | khoảng 92 g | khoảng 70 g |
| Nhựa xả bỏ | khoảng 305 g | khoảng 227 g |
| Support (bỏ đi) | khoảng 14 g | khoảng 11 g |
| **Tổng nhựa kéo ra từ cuộn** | **khoảng 411 g** | **khoảng 308 g** |

Nhựa lấy từ từng cuộn (đã gồm nhựa xả):

| Khay | Lần 1 – Bubu | Lần 2 – Dudu |
|---|---|---|
| 1 Trắng | khoảng 241 g | khoảng 49 g |
| 2 Xanh | khoảng 100 g | khoảng 66 g |
| 3 Đen | khoảng 56 g | khoảng 44 g |
| 4 | Hồng: khoảng 14 g | Nâu: khoảng 149 g |

- Cộng hai lần, cuộn **Trắng cần khoảng 290 g**, Xanh 165 g, Đen 100 g, Nâu 150 g, Hồng 15 g. Nên dư thêm
  khoảng 20 %.
- Nên bắt đầu mỗi lần in vào buổi sáng để máy chạy qua đêm.
- Số chính xác: xem trong Bambu Studio sau khi bấm *Slice*.

## 8. Ghi chú kỹ thuật

- Sửa thêm so với nhánh `big`: ở đỉnh tai đen bên phải của Bubu có **một chấm xanh 1 lớp**.
  - Nguyên nhân: lõi thân trong mũ ở Z 85,80–86,60 được in xanh và lộ ra đúng chỗ tai.
  - Đã đổi đoạn lõi đó sang **đen**, trùng màu tai. Ảnh: `preview/bubu_cu_tai.png`.
- Sửa khoá thắt lưng Bubu: thắt lưng đen phồng ra trước, đè mất cạnh phải và một phần cạnh trên của khung khoá,
  làm khoá trông hở như chữ C.
  - Đã gọt phần thắt lưng nằm trước khoá (3,9 mm³). Khung khoá giờ kín 4 cạnh như Dudu.
  - Ảnh trước/sau (mô phỏng từ G-code): `preview/khoa_bubu_truoc_sau.png`.
  - Số lần đổi màu và lượng nhựa không đổi.
- Đã bỏ khỏi Dudu:
  - dây đèn và các bóng đèn;
  - mấu chân dây đèn trên tấm lót;
  - đoạn thắt lưng thừa che trước khoá.
- Màu khoá thắt lưng được chọn theo số lần đổi màu đo thực tế:
  - Bubu: in trắng 642 lần, in hồng 683 lần (thêm khoảng 15 g nhựa xả). Chọn **trắng**.
  - Dudu: in nâu 486 lần, in trắng 519 lần (thêm khoảng 20 g nhựa xả). Chọn **nâu**.
- Kiểm tra file:
  - file Bubu 19 part, file Dudu 18 part (kể cả đế), đều kín nước, 0 lỗi lưới;
  - mỗi file dùng đúng 4 màu;
  - ảnh render mọi góc trong `preview/`.
- Mã nguồn dựng bản này: `tools/save5_build.py`, rồi ghi file bằng `tools/write3mf2.py`.
