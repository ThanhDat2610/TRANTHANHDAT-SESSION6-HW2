# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` | `drivers: list` (danh sách tên/mã tài xế), `k: int` (số lượt xoay; dương: xoay trái, âm: xoay phải) | `list` **mới** chứa các phần tử của `drivers` sau khi xoay trái `k` bước; `drivers` gốc giữ nguyên | - **Bẫy 1** (`k = 0` hoặc `k = n`): trả về bản sao mới giống thứ tự `drivers`.<br>- **Bẫy 2** (`k > n`, vd `k = 7, n = 5`): tương đương xoay `k % n` bước.<br>- **Bẫy 3** (`k < 0`, vd `k = -1`): xoay phải `|k| % n` bước (tương đương xoay trái `k % n` bước).<br>- **Bẫy 4** (`drivers = []` hoặc 1 phần tử): trả về `[]` hoặc `[drivers[0]]` (list mới), không sửa `drivers`.<br>- **Bẫy 5** (`n = 100.000, k = 99.999`): kết quả đúng nhưng thời gian $O(n^2)$, vượt quá 1 giây nên chỉ dùng cho dữ liệu nhỏ để đối chiếu. |
| `rotate_v2(drivers, k)` | `drivers: list`, `k: int` | `list` **mới** giống hoàn toàn kết quả của `rotate_v1(drivers, k)`; `drivers` gốc giữ nguyên | - **Bẫy 1–4**: trả về giống hệt `rotate_v1`, luôn tạo list mới và không sửa `drivers`.<br>- **Bẫy 5** (`n = 100.000, k = 99.999`): hoàn thành trong vài mili-giây (< 1 giây). |
| `next_round_message(drivers, k)` | `drivers: list`, `k: int` | `str` dạng `"Sau {k} lượt, tài xế ưu tiên: {p0}, tiếp theo: {p1}, {p2}"` (tối đa 2 tài xế tiếp theo) | - **Bẫy 1–3**: giữ nguyên giá trị `{k}` trong câu thông báo, tài xế ưu tiên và tiếp theo tính theo `k % n`.<br>- **Bẫy 4a** (`drivers = []`): `"Chưa có tài xế nào trong hàng."`<br>- **Bẫy 4b** (`len(drivers) == 1`): `"Sau {k} lượt, tài xế ưu tiên: {p0}, tiếp theo: "` (phần sau `"tiếp theo: "` để trống); `drivers` gốc không đổi.<br>- **Bẫy 5** (`n = 100.000, k = 99.999`): trả về chuỗi đúng trong < 1 giây. |

## 2. Giải pháp 1

Ý tưởng: Tạo bản sao `result = list(drivers)` để giữ nguyên danh sách gốc, sau đó chuẩn hóa số lượt cần xoay `steps = k % len(result)` nhằm xử lý đồng nhất các trường hợp `k = 0`, `k > n` và `k < 0`. Cuối cùng lặp `steps` lần thao tác lấy tài xế đứng đầu hàng bằng `pop(0)` rồi đưa về cuối hàng bằng `append`.

Minh họa trên ví dụ ở mục 1 (`drivers = ["An", "Bình", "Chi", "Dũng", "Em"]`, `k = 2`):
- Khởi tạo bản sao `result = ["An", "Bình", "Chi", "Dũng", "Em"]`, tính `steps = 2 % 5 = 2`.
- Lượt 1: `pop(0)` lấy `"An"` (4 phần tử sau dồn sang trái 1 ô), `append("An")` -> `["Bình", "Chi", "Dũng", "Em", "An"]`.
- Lượt 2: `pop(0)` lấy `"Bình"` (4 phần tử sau dồn sang trái 1 ô), `append("Bình")` -> `["Chi", "Dũng", "Em", "An", "Bình"]`.

Mã giả:
```text
HÀM rotate_v1(drivers, k):
    NẾU drivers rỗng:
        TRẢ VỀ []
    result <- sao chép drivers sang list mới
    steps <- k mod độ_dài(result)
    LẶP steps lần:
        first <- lấy và xóa phần tử vị trí 0 của result   // dồn n - 1 phần tử còn lại sang trái
        thêm first vào cuối result
    TRẢ VỀ result
```

## 3. Giải pháp 2

Ý tưởng: Nếu danh sách rỗng thì trả về `[]`; ngược lại tính trực tiếp điểm cắt `steps = k % len(drivers)` (phép `%` trong Python luôn cho kết quả thuộc `[0, n - 1]` ngay cả khi `k < 0`). Sau đó cắt ghép hai lát cắt `drivers[steps:] + drivers[:steps]` để đặt ngay phần từ `steps` đến cuối lên đầu và phần từ đầu đến `steps - 1` xuống cuối trong một list mới, không phải dịch phần tử lặp đi lặp lại.

Minh họa trên ví dụ ở mục 1 (`drivers = ["An", "Bình", "Chi", "Dũng", "Em"]`, `k = 2`):
- `n = 5`, `steps = 2 % 5 = 2`.
- `drivers[2:]` cho `["Chi", "Dũng", "Em"]`; `drivers[:2]` cho `["An", "Bình"]`.
- Ghép lại thành `["Chi", "Dũng", "Em", "An", "Bình"]`.

Mã giả:
```text
HÀM rotate_v2(drivers, k):
    NẾU drivers rỗng:
        TRẢ VỀ []
    steps <- k mod độ_dài(drivers)
    TRẢ VỀ lát_cắt(drivers, từ steps đến hết) + lát_cắt(drivers, từ 0 đến trước steps)
```

## 4. Đo thời gian và số thao tác

Cách đếm bằng biến đếm `ops` (số tham chiếu phải dịch / ghi):
- **Giải pháp 1**: `n` tham chiếu khi sao chép `list(drivers)` ban đầu; trong mỗi bước lặp, `pop(0)` dịch `n - 1` tham chiếu sang trái và `append` ghi `1` tham chiếu vào cuối (tổng `n` thao tác mỗi bước). Tổng cộng: `n + steps * n` (với `k = n - 1` là $n^2$; riêng trong vòng lặp xoay là $n(n - 1)$).
- **Giải pháp 2**: cắt `drivers[steps:]` và `drivers[:steps]` sao chép `n` tham chiếu, sau đó phép `+` chép `n` tham chiếu vào list kết quả (tổng `2n` thao tác mức CPython; nếu tính số lần gán vị trí trực tiếp cho từng tài xế thì là `n`).

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 (vòng lặp / tổng) | Số thao tác GP2 (ghi trực tiếp / cắt+ghép) |
|---|---|---|---|---|
| `n = 10.000`, `k = 9.999` | 0.021345 | 0.000066 | 99.990.000 / 100.000.000 | 10.000 / 20.000 |
| `n = 20.000`, `k = 19.999` | 0.073562 | 0.000278 | 399.980.000 / 400.000.000 | 20.000 / 40.000 |
| `n = 40.000`, `k = 39.999` | 0.294053 | 0.000577 | 1.599.960.000 / 1.600.000.000 | 40.000 / 80.000 |

*(Ghi chú đo: dùng `timeit.timeit` với `number=1` cho Giải pháp 1 và trung bình `number=200` cho Giải pháp 2 để tránh sai số độ phân giải đồng hồ ở khoảng dưới 1 ms.)*

Phiên bản Python và máy đo: Python 3.11.0 | Hệ điều hành: Windows (`Windows-10-10.0.26200-SP0`, AMD64) | CPU: AMD Ryzen 5 6600H with Radeon Graphics (12 luồng) | RAM: 15.2 GB.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(n + (k \bmod n) \cdot n)$, trường hợp xấu nhất $O(n^2)$ khi $k \approx n$ | $O(n)$ trong mọi trường hợp |
| Bộ nhớ phụ (Big-O) | $O(n)$ (lưu bản sao danh sách kết quả) | $O(n)$ (hai lát cắt và danh sách kết quả) |
| Kết quả đo | `0.294053` giây tại $n = 40.000$ (tăng ~4 lần khi $n$ tăng gấp đôi; ước tính ~1.84 giây tại $n = 100.000$, vượt 1 giây) | `0.000577` giây tại $n = 40.000$ (tăng ~2 lần khi $n$ tăng gấp đôi; nhanh hơn ~510 lần so với GP1) |
| Dễ đọc, dễ bảo trì | Dễ hiểu vì mô phỏng sát hành động thực tế, nhưng cần vòng lặp và dễ gặp lỗi biên nếu quên kiểm tra rỗng hoặc `k` âm | Rất ngắn gọn (3 dòng), dùng cú pháp slicing chuẩn Python, ít nhánh rẽ nên dễ đọc và khó phát sinh lỗi |
| Phù hợp với bối cảnh | Không phù hợp cho sân bay lớn ($n = 100.000, k = 99.999$) vì chậm bậc hai; chỉ hợp để kiểm chứng logic ở dữ liệu nhỏ | Rất phù hợp: đáp ứng tức thì dưới 1 giây cho 100.000 tài xế, giữ nguyên danh sách gốc |

Giải pháp được chọn và lý do: Chọn **Giải pháp 2 (`rotate_v2`)** cho hàm `next_round_message` vì độ phức tạp thời gian là $O(n)$ (thực đo tại $n = 40.000$ chỉ mất `0.000577` giây, nhanh hơn khoảng 510 lần so với Giải pháp 1 vốn mất `0.294053` giây và có xu hướng vượt mốc 1 giây ở $n = 100.000$), đồng thời mã nguồn ngắn gọn, dễ bảo trì, không làm thay đổi danh sách `drivers` gốc và xử lý thống nhất mọi giá trị `k` âm, bằng `0` hay lớn hơn `n`.

## 6. Chạy tay

Chạy tay với `drivers = ["An", "Bình", "Chi", "Dũng", "Em"]` (`n = 5`) và `k = 7` (`steps = 7 % 5 = 2`):

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Khởi tạo / Chuẩn bị | `result = ["An", "Bình", "Chi", "Dũng", "Em"]` (sao chép 5 tham chiếu), `steps = 7 % 5 = 2` | `steps = 7 % 5 = 2` (tách điểm cắt tại chỉ số `2`) |
| Bước 1 | `pop(0)` lấy `"An"` (dịch 4 tham chiếu trái), `append("An")` -> `["Bình", "Chi", "Dũng", "Em", "An"]` | Cắt `drivers[2:]`: ghi `"Chi"` vào `[0]`, `"Dũng"` vào `[1]`, `"Em"` vào `[2]` (3 tham chiếu) |
| Bước 2 | `pop(0)` lấy `"Bình"` (dịch 4 tham chiếu trái), `append("Bình")` -> `["Chi", "Dũng", "Em", "An", "Bình"]` | Cắt `drivers[:2]`: ghi `"An"` vào `[3]`, `"Bình"` vào `[4]` (2 tham chiếu) |
| Kết quả cuối | `["Chi", "Dũng", "Em", "An", "Bình"]` | Ghép `drivers[2:] + drivers[:2]` -> `["Chi", "Dũng", "Em", "An", "Bình"]` |

Số tham chiếu phải dịch: giải pháp 1 phải dịch **8** tham chiếu trong 2 lần `pop(0)` (tổng **10** thao tác chuyển tham chiếu trong vòng xoay nếu tính cả 2 lần `append`, hoặc **15** nếu tính thêm 5 tham chiếu sao chép `list(drivers)` ban đầu; trường hợp lặp thô 7 bước không rút gọn `% n` sẽ là 28 lần dịch / 35 thao tác vòng lặp); giải pháp 2 không cần dồn lại phần tử nào, chỉ ghi trực tiếp **5** tham chiếu vào đúng vị trí qua 2 lát cắt (và chép **5** tham chiếu khi phép `+` ghép thành list mới, tổng **10** thao tác tham chiếu mức CPython).
