"""Bảng kê bưu phẩm trong ngày của Viettel Post: trộn danh sách đã xếp của nhiều bưu cục thành một bảng kê."""

import re


def make_offices():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên bưu cục, list (giờ nhận, mã bưu phẩm) đã xếp theo giờ)."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Giờ dạng HH:MM từ 06:00 đến 21:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm vào cuối bưu cục thứ office_text (đếm từ 1); trả (mã, tên bưu cục).

    Kiểm tra theo thứ tự: số bưu cục, mã (VP và 4 chữ số, không trùng ở mọi bưu cục), giờ, giờ không sớm hơn bưu phẩm cuối.
    """
    office_text = str(office_text).strip()
    if re.fullmatch(r"[0-9]+", office_text) is None:
        raise ValueError(f"Bưu cục phải từ 1 đến {len(offices)}")
    office_number = int(office_text)
    if not 1 <= office_number <= len(offices):
        raise ValueError(f"Bưu cục phải từ 1 đến {len(offices)}")

    normalized_code = str(code).strip().upper()
    if re.fullmatch(r"VP[0-9]{4}", normalized_code) is None:
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")

    for _, parcels in offices:
        if any(parcel_code.upper() == normalized_code for _, parcel_code in parcels):
            raise ValueError(f"Mã bưu phẩm đã có: {normalized_code}")

    normalized_time = check_time(str(time_text))
    office_name, parcels = offices[office_number - 1]
    if parcels and normalized_time < parcels[-1][0]:
        raise ValueError(
            f"Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục ({parcels[-1][0]})"
        )

    parcels.append((normalized_time, normalized_code))
    return normalized_code, office_name


def merge_two(left, right):
    """Trộn hai list đã xếp theo giờ thành list MỚI; cùng giờ lấy left trước; trả (list, số phép so sánh)."""
    merged = []
    left_index = 0
    right_index = 0
    comparisons = 0

    while left_index < len(left) and right_index < len(right):
        comparisons += 1
        if left[left_index][0] <= right[right_index][0]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged, comparisons


def merge_all(offices):
    """Bảng kê chung: trộn lần lượt từng bưu cục vào kết quả (bắt đầu từ list rỗng); trả (list MỚI, tổng số phép so sánh).

    Cùng giờ thì bưu phẩm của bưu cục đứng trước trong danh sách đi trước. Không sửa dữ liệu bưu cục.
    """
    merged = []
    total_comparisons = 0
    for _, parcels in offices:
        merged, comparisons = merge_two(merged, parcels)
        total_comparisons += comparisons
    return merged, total_comparisons


def in_window(offices, start_text, end_text):
    """Các bưu phẩm của bảng kê chung có giờ nhận từ start đến end (tính cả hai đầu)."""
    start_time = check_time(str(start_text))
    end_time = check_time(str(end_text))
    if start_time > end_time:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")

    manifest, _ = merge_all(offices)
    return [parcel for parcel in manifest if start_time <= parcel[0] <= end_time]
