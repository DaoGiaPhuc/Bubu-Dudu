# Hướng dẫn in Bubu & Dudu BẢN TO ×1,5 trên Bambu Lab P2S + 1 AMS 2 Pro (4 khay)

> **Nhánh `big`:** cùng thiết kế với nhánh `main`, phóng to đều **1,5 lần**. Bubu cao khoảng **12,1 cm**,
> Dudu khoảng **11,2 cm** khi lắp đế; thân chính của cả hai lớn hơn thẻ ngân hàng.
> **Các số đo nêu trong phần lịch sử chỉnh sửa (v4–v5.7) là của bản thường.** Ở bản TO, mọi kích thước hình
> nhân 1,5 (ví dụ: đế Ø64,5 mm, lỗ treo Ø6,75 mm, ray khoá cao 2,4 mm, trần rãnh bắc cầu khoảng 6,6 mm).
> Những thông số của máy in thì **giữ nguyên**: lớp 0,16 mm, khe hở khoá đế, tấm lót 0,52 mm, cầu bẻ 0,6 mm.
> Các mục 2, 3, 5 và 6 bên dưới đã ghi số của bản TO.
>
> Bản TO được kiểm tra lại toàn bộ như bản thường:
> - 41 part kín nước, 0 lỗi lưới; nằm gọn trong bàn in;
> - mô phỏng từng lớp: tối đa 4 màu mỗi lớp, màu cần dùng luôn có sẵn trong khay;
> - không điểm support nào chạm lên phần tô màu mặt;
> - khoá đế khít như bản thường.
>
> Hai chỗ được chỉnh riêng cho bản TO:
> - thắt lưng Dudu hạ 0,1 mm, để lần dừng Z 20,68 có đủ 2 lớp an toàn;
> - chóp bóng đèn vàng của Dudu được cắt phẳng 0,1 mm (bỏ 1 lớp vụn chỉ 0,02 mm³), để không phải
>   đổi màu thêm.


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
  ngay trên tâm đầu để móc khoá treo thẳng. Bubu cao 79,4 mm, Dudu 72,9 mm (tính cả đế cũ; xem v5.5).
- **Chỉnh sửa v5.3:** gạc Dudu được đặt **đúng giữa bề rộng băng đô** và cắm sâu vào băng (không
  còn chìa ra mép). Móc treo được dời **ngay trên tâm đầu** nên khi treo gần như thẳng đứng
  (lệch khoảng 1–2°, trước đây 6–9°).
- **Chỉnh sửa v5.5 (gáy Dudu + đế tháo lắp):** gáy Dudu được bo tròn liền một đường cong. Cả hai bé có
  **đế rời màu đen** tròn **Ø43 mm**, dày 3,5 mm, tâm đế đặt ngay dưới trọng tâm của từng bé.
- **Chỉnh sửa v5.6 (in chắc, sạch, không lỗi):** sửa toàn bộ 16 rủi ro tìm thấy khi kiểm tra file v5.5.
  - **Khoá đế mới (đuôi én côn tự khoá):** ray trên đế và rãnh dưới đế giày có **cùng độ côn**
    (mỗi bên rộng thêm 0,07 mm cho mỗi mm chiều dài). Ray cao 1,6 mm, chân 2,5 mm, đỉnh 4,0 mm.
    Rãnh **kín ở phía mặt** (chặn cứng) và **mở ở phía lưng**. Góc côn khoảng 3,4°, nhỏ hơn góc ma sát
    của PLA, nên khi đẩy vào là tự kẹt chặt, không lỏng lắc. Nếu in hơi chật hay hơi lỏng thì bé chỉ
    dừng sớm hay muộn hơn chút ít chứ không bị kẹt cứng.
  - **Rãnh giữ đúng hình thang ngược như cũ**, trần phẳng, ray đỉnh phẳng (đã thử trần mái nhọn và ray
    có sống mái ở v5.6/v5.6.1, nhưng giữ lại kiểu cũ cho gọn). Trần rãnh in dạng **bắc cầu ngắn khoảng
    4,4 mm**, phía trên ray chừa sẵn 0,3 mm cho cầu võng nhẹ. Hai bé đặt sẵn tuỳ chọn **"Don't support
    bridges"** để máy không nhét support vào trong rãnh.
  - **Tấm lót in (`Tam_lot_in`, bỏ sau khi in):** tấm mỏng 0,52 mm bao quanh hai bàn chân (và hai đầu
    dây đèn của Dudu). Tấm cách chân 0,5 mm, nối với chân bằng các **cầu bẻ nhỏ 0,6 mm**. Tấm giúp bám
    bàn in tốt hơn brim mà không dính vào miệng rãnh đuôi én. **Brim đã tắt.**
  - **Lấp đầy tự đỡ, không cần support** ở những chỗ trước đây support sẽ chạm vào mặt hay da:
    - dưới vành lông mũ Bubu (khối trắng dốc 50°);
    - khoang rỗng kín trong mũ Bubu (khối xanh 1,9 cm³), giúp chân móc treo chắc hơn hẳn;
    - mút hai đầu băng đô Dudu (vát xanh 48°, phẳng sắc, nằm gọn dưới mút băng).
    Đã kiểm tra: **không còn điểm support nào chạm lên phần tô màu mặt** (mắt, miệng, má) của cả hai bé.
  - **Lỗ móc treo hình giọt nước** (đỉnh nhọn 45°): in đẹp không cần support. Thanh trên lỗ dày 2,0 mm.
  - **Gạc Dudu:** sửa các khối cầu bị lộn mặt trong lưới gốc nên đầu gạc tròn, kín. Gạc tự đứng, không
    cần support.
  - **Lưới:** toàn bộ 34 part đều kín nước (watertight, manifold). Đã giảm số tam giác từ 5,0 triệu
    xuống 2,2 triệu với sai lệch ≤ 0,016 mm (nhỏ hơn rất nhiều so với lớp in 0,16 mm). File nhẹ còn 29 MB.
  - Xoá các vệt màu vụn 1 lớp ở mép giày Bubu (đường viền giày được cắt phẳng ở 3,1 mm). Có thêm ảnh xem trước cho từng bàn in trong Bambu Studio.
- **v5.7 (tối ưu nhựa và thời gian, bề ngoài giữ nguyên):**
  - Phần lõi thân nằm kín trong mũ hoặc áo được tách thành các part `..._trong_ao` (bị che), in bằng màu
    đang in ở lớp đó. Nhờ vậy máy không phải đổi màu chỉ để in phần không ai thấy.
    - Bubu có 3 part như vậy, Dudu có 4. Tổng cộng 41 part, đều kín nước.
    - Kết quả: bớt khoảng 90 lần đổi màu, khoảng 1,2–1,8 giờ và 20–40 g nhựa xả.
  - Hai đế đen bật *Flush into objects' infill*.
  - Lịch thay cuộn không đổi: các màu mới dùng đều đã có sẵn trong khay ở đúng lớp đó (đã mô phỏng lại
    toàn bộ từng lớp).
  - **Không xoá hay dời các part `..._trong_ao`.** Chúng nằm đúng chỗ của thân bên trong áo.
  - **Viền giày Bubu phẳng hẳn:** trước đó viền giày còn những răng cưa trắng nhỏ (cao 0,2–0,4 mm) đâm xuống
    phần đen. Nay toàn bộ phần dưới 3,1 mm là đen, nên viền giày là một đường thẳng sắc. Ảnh so sánh:
    `preview/vien_giay_truoc_sau.png`.
- **Bàn in 1 = Bubu + 2 đế đen** (`De_Bubu`, `De_Dudu`), **Bàn in 2 = Dudu**. Lệnh dừng (Pause) để
  đổi cuộn đã đặt sẵn ở đúng lớp.
- Hai bé in **đứng trên hai bàn chân**, trên tấm lót in. Chiều cao khi lắp lên đế (bản TO): Bubu khoảng
  121 mm, Dudu khoảng 112 mm.
- Cài đặt riêng đã lưu trong từng object (Bambu Studio tự áp dụng):
  - **Hai bé:** lớp 0,16 mm, 3 vòng tường, infill 15 %, support **tree (auto)** với góc 30°, không
    support dưới cầu (bridge), seam ở sau lưng, không brim.
  - **Đế:** lớp 0,16 mm, 3 vòng tường, infill 20 %, không support, không brim.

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

Khi mở file: chọn máy **Bambu Lab P2S 0.4 nozzle** và profile **0.16mm High Quality @BBL P2S**,
filament **Bambu PLA Basic** (hoặc PLA bất kỳ).
**Giữ lớp 0,16 mm** (đã đặt sẵn trong từng object): các lệnh dừng được tính đúng theo lớp 0,16 mm.

File **cố ý không kèm** bộ cài đặt máy/filament (project settings). Nếu nhúng một bộ cài đặt không đầy đủ,
Bambu Studio sẽ lấy giá trị mặc định chung cho G-code khởi động, nhiệt độ và giới hạn tốc độ, rất dễ sai
với P2S. Để Bambu Studio dùng profile chính hãng của P2S là an toàn nhất. Nếu Bambu Studio chưa tự tạo
đủ 9 filament, bấm **+** ở mục Filament cho đủ 9 và đặt màu theo bảng trên (thứ tự quan trọng, vì mỗi
part đã được gán sẵn số filament).

## 2. Bàn in 1 – Bubu + 2 đế đen (đúng 100% màu, dừng 1 lần)

Gán khay AMS khi bấm *Print plate*:

| Khay AMS | Lúc bắt đầu | Gán filament |
|---|---|---|
| Khay 1 | Trắng | F1 |
| Khay 2 | Xanh dương | F2 |
| Khay 3 | Đen | F3 |
| Khay 4 | **Vàng** | F4 **và** F5 (gán cả hai vào khay 4) |

- Hai đế đen in bằng khay 3 (Đen) ngay từ đầu và xong trước khi máy dừng.
- **Dừng ở Z = 32,20 mm**: rút cuộn Vàng ra khỏi khay 4, lắp cuộn **Hồng** vào rồi bấm Resume.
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
| 9,32 | Khay 3: Vàng → **Trắng** (gấu áo; bóng vàng đã in xong) |
| 15,24 | Khay 3: Trắng → **Đen** (thắt lưng) |
| 20,68 | Khay 3: Đen → **Trắng** (cổ tay áo, nút, cổ áo, bóng đèn trắng) |
| 37,48 | Khay 3: Trắng → **Đen** (mắt, miệng, móc khóa) **và** Khay 4: Xanh lá → **Cam** (má). Thay cả hai rồi mới Resume |
| 66,12 | Khay 4: Cam → **Nâu đậm** (gạc, lòng tai) |

Đã mô phỏng từng lớp: mỗi lớp cần tối đa 4 màu và màu cần dùng luôn có sẵn trong khay. Lệnh dừng của bản
TO được tính lại tự động từ từng lớp (`tools/sched.py`): mỗi lệnh dừng đặt ở giữa khoảng an toàn (khoảng
mà cuộn cũ đã dùng xong và cuộn mới chưa cần tới).

**Màu bóng đèn với 4 khay:** bóng ở hai đầu dây rủ thấp (in xong trước lần dừng 9,32 mm) in **vàng** (khay 3 bắt
đầu bằng cuộn vàng), bóng ở ngực/vai in **trắng**, bóng nằm trên thắt lưng đen in **xanh dương**.
Ở độ cao thắt lưng, máy đã dùng đủ 4 màu (nâu, xanh, đen, xanh lá), nên:
- khóa thắt lưng của Dudu in **nâu sáng** (giống khóa đồng, nổi rõ trên thắt lưng đen);
- không thể có bóng đỏ/vàng ở giữa người nếu không thêm AMS.

Nếu sau này có thêm AMS thứ 2, chỉ cần đổi màu filament của các part `Khoa_that_lung` và
`Bong_den` trong Bambu Studio là in đúng 100% màu.

## 4. Sau khi in: bỏ tấm lót

1. Bẻ nhẹ tấm lót mỏng quanh chân (các cầu nối chỉ 0,6 mm, bẻ là rời). Dùng dao gọt phần cầu còn sót ở mép
   đế giày cho phẳng.
2. Gỡ support dạng tree. Support chỉ nằm ở mặt dưới các chi tiết nhô ra, **không chạm lên mặt**:
   - dưới cằm (đỡ trên cổ áo);
   - dưới gấu áo (đỡ trên chân);
   - khóa thắt lưng;
   - quả bông đuôi mũ Bubu;
   - tay và dây đèn của Dudu;
   - khe nhỏ giữa hai chân;
   - một chấm nhỏ ở đỉnh tai Dudu.
3. Kiểm tra miệng rãnh dưới mỗi đế giày. Nếu còn ba-via, gọt nhẹ.

**Vì sao cằm vẫn dùng support:** đã thử lấp đầy dưới cằm để khỏi cần support, nhưng khối lấp làm biến dạng
dáng đầu (thành hình phễu) và lem màu nâu/trắng xuống cổ áo. Vì vậy giữ support tree ở cằm. Support chỉ
đỡ ở vành dưới cằm, nằm khuất phía dưới.

## 5. Lắp và tháo đế

Ray trên đế có đầu hẹp ở phía trước (phía mặt bé) và đầu rộng ở phía sau.

Sau khi in, nhìn vào miệng rãnh ở gót giày: nếu trần cầu có sợi nhựa võng xuống, dùng dao gọt nhẹ cho phẳng
rồi mới lắp.

1. Xoay bé **cùng hướng với đế**: mặt bé quay về phía đầu hẹp của ray.
2. Đặt bé lên đế **lệch về phía trước (phía mặt) khoảng 14 mm (Bubu) / 10 mm (Dudu)**, sao cho gót giày nằm
   ngay trước đầu ray và miệng rãnh (mở ở gót) thẳng hàng với ray.
3. **Đẩy bé lùi về phía sau (phía lưng)**: ray trượt vào rãnh. Đẩy tới khi **chặt tay**; lúc này bé đã khoá
   cứng, không nhấc lên hay nghiêng đổ được.
4. **Tháo:** giữ đế, **đẩy bé về phía trước (phía mặt)** cho ray trượt ra, rồi nhấc lên.

Mô phỏng độ khít (`tools/audit_lock.py`):
- In đúng kích thước: bé vào hết 12,0 mm ray (Bubu) / 8,6 mm (Dudu) và chạm chặn.
- In chật hơn 0,1 mm mỗi bên: bé vẫn khoá chặt, chỉ dừng sớm hơn khoảng 0,9 mm.

Nếu quá chặt, chà nhẹ hai bên ray bằng giấy nhám 400.

Dây đèn của Dudu: hai đầu dây có chân phẳng chạm bàn in (để không treo lơ lửng khi in). Khi lắp lên đế,
hai đầu dây nằm ngoài mép đế, cách mặt bàn khoảng 5 mm, không chạm đế.

## 6. Mẹo

- Lúc máy đang dừng, khay cần đổi không nạp filament vào đầu in nên có thể rút cuộn ra.
  Nếu dùng cuộn không có RFID, hãy chọn lại loại PLA và màu cho khay đó trên màn hình máy.
- **Thời gian và nhựa (ước lượng, xem số chính xác trong Bambu Studio sau khi Slice):**
  - Bàn 1 (Bubu + 2 đế): khoảng 720 lần đổi màu, tổng khoảng 14–19 giờ, nhựa thành phẩm khoảng 150 g,
    nhựa xả bỏ khoảng 135–310 g. Dừng thay cuộn sau khoảng 4,3–5,8 giờ.
  - Bàn 2 (Dudu): khoảng 835 lần đổi màu, tổng khoảng 14–19,5 giờ, nhựa thành phẩm khoảng 107 g, nhựa xả
    bỏ khoảng 155–360 g. Năm lần dừng rơi vào khoảng 1,3–2 h, 2,4–3,5 h, 3,8–5,5 h, 6,5–9,5 h và 9,2–13 h sau
    khi bắt đầu, nên in bàn 2 từ thật sớm.
  - Vì sao không gộp 2 bé vào một bàn: xem mục *Vì sao không in 2 bé chung 1 bàn?* trong `README.md`
    (thiếu khay ở 78 lớp, và gộp còn đổi màu nhiều hơn khoảng 9 %).
  - Mỗi cuộn nên còn ít nhất khoảng 300 g, nhất là trắng, xanh dương và nâu sáng.
- Ảnh xem trước nằm trong thư mục `preview/` (ảnh render từ chính file 3MF, mọi góc).
- Mã nguồn tạo file nằm trong thư mục `tools/` (đọc màu từ các file Ref, làm sạch thân, may trang phục theo thân, dựng project Bambu, mô phỏng từng lớp, các bước sửa lỗi v5.6 `fix56.py`, `vfill.py`, `band3.py`, `decim.py` và các script kiểm tra `audit*.py`, `rb_check.py`).
