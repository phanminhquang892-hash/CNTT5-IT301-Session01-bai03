# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | Chuỗi | Giờ kiểu int từ 0 đến 23 | Bỏ khoảng trắng hai đầu; sai định dạng hoặc ngoài khoảng trả về None |
| `count_by_hour(times)` | List chuỗi | (list 24 số đếm, số dòng lỗi) | Dòng sai được tính vào số lỗi; nếu không có đơn hợp lệ thì 24 ô đều bằng 0 |
| `peak_hour_message(times)` | List chuỗi | Chuỗi thông báo giờ cao điểm, số đơn và số lỗi | Bằng nhau chọn giờ sớm hơn; giờ một chữ số thêm 0; không có đơn hợp lệ thì thông báo chưa có đơn hàng hợp lệ và số lỗi |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Một ngày có 24 giờ nên mỗi đơn chỉ cần tăng ô đếm của giờ tương ứng, không cần lưu lại từng đơn

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

Các ô còn lại bằng 0, có 3 dòng lỗi

## 3. Các bước kiểm tra trong parse_hour

- Xóa khoảng trắng hai đầu
- Kiểm tra độ dài bằng 5 và dấu `:` ở vị trí 2
- Kiểm tra phần giờ và phút đều là chữ số ASCII
- Chuyển giờ, phút sang số nguyên rồi kiểm tra giờ từ 0 đến 23, phút từ 0 đến 59

Kiểm tra trước khi gọi `int()` để tránh đọc sai định dạng hoặc gặp lỗi khi chuyển chuỗi không hợp lệ sang số

## 4. Mã giả của peak_hour_message

counts, invalid = count_by_hour(times)
peak = 0
Duyệt hour từ 1 đến 23:
    Nếu counts[hour] > counts[peak]:
        peak = hour
Nếu counts[peak] bằng 0:
    Trả về thông báo chưa có đơn hợp lệ và số lỗi
Trả về thông báo giờ peak (2 chữ số), số đơn và số lỗi


Duyệt từ giờ nhỏ đến giờ lớn và chỉ cập nhật khi số đơn lớn hơn, nên nếu bằng nhau thì giữ giờ sớm hơn

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

Giả sử độ dài mỗi chuỗi thời gian bị giới hạn Nếu chuỗi dài tùy ý thì `strip()` có thể tốn thời gian và bộ nhớ theo độ dài chuỗi

Cách lưu tất cả các giờ rồi sắp xếp tốn O(n log n) thời gian trong trường hợp xấu nhất và O(n) bộ nhớ để lưu list Cách 24 ô đếm chỉ duyệt một lần và dùng số ô cố định

## 6. Thêm khung giờ vắng nhất

Duyệt 24 ô, tìm ô có số đơn nhỏ nhất nhưng lớn hơn 0 Nếu không có ô nào như vậy thì không có giờ vắng nhất Không cần thêm list, độ phức tạp vẫn là O(n) thời gian và O(1) bộ nhớ phụ
