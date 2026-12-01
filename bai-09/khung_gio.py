"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    text = text.strip()
    if len(text) != 5 or text[2] != ":":
        return None
    if not text.isascii() or not text[:2].isdigit() or not text[3:].isdigit():
        return None
    hour, minute = int(text[:2]), int(text[3:])
    if hour > 23 or minute > 59:
        return None
    return hour


def count_by_hour(times):
    counts = [0] * 24  # 24 ô cố định, bộ nhớ phụ O(1)
    invalid = 0
    for text in times:  # Duyệt danh sách một lần, O(n)
        hour = parse_hour(text)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    counts, invalid = count_by_hour(times)
    peak = 0
    for hour in range(1, 24):  # Chỉ xét 24 giờ, giữ giờ sớm nếu bằng nhau
        if counts[hour] > counts[peak]:
            peak = hour
    if counts[peak] == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return f"Giờ cao điểm: {peak:02d}:00 - {peak:02d}:59 ({counts[peak]} đơn). Bỏ qua {invalid} dòng lỗi."


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
