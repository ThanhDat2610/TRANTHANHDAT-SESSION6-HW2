"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers.

    Ý tưởng: sao chép danh sách, chuẩn hóa bước xoay k % n, lặp bước lấy phần tử
    đầu bằng pop(0) rồi đưa xuống cuối bằng append.
    Độ phức tạp: thời gian O(n^2) trong trường hợp xấu nhất (k gần n), bộ nhớ phụ O(n).
    """
    if not drivers:
        return []
    result = list(drivers)
    steps = k % len(result)
    for _ in range(steps):
        result.append(result.pop(0))
    return result


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai.

    Ý tưởng: chuẩn hóa bước xoay steps = k % n rồi cắt ghép hai lát cắt
    drivers[steps:] + drivers[:steps] để tạo trực tiếp danh sách kết quả mới.
    Độ phức tạp: thời gian O(n), bộ nhớ phụ O(n).
    """
    if not drivers:
        return []
    steps = k % len(drivers)
    return drivers[steps:] + drivers[:steps]


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn.

    Ý tưởng: dùng rotate_v2 (O(n)) để lấy danh sách sau k lượt rồi định dạng
    tài xế đứng đầu cùng tối đa 2 tài xế kế tiếp.
    Độ phức tạp: thời gian O(n), bộ nhớ phụ O(n).
    """
    if not drivers:
        return "Chưa có tài xế nào trong hàng."
    rotated = rotate_v2(drivers, k)
    next_drivers = ", ".join(rotated[1:3])
    return f"Sau {k} lượt, tài xế ưu tiên: {rotated[0]}, tiếp theo: {next_drivers}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
