# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem các bưu cục | Không có thêm input | In tên mỗi bưu cục và số bưu phẩm | Bưu cục rỗng vẫn được hiển thị với số lượng 0 |
| Nhận bưu phẩm | Số bưu cục, mã `VP` + 4 chữ số, giờ `HH:MM` | Thêm vào cuối danh sách đã xếp và in bưu cục nhận | Kiểm tra theo thứ tự: số bưu cục sai; mã sai; mã trùng; giờ sai; giờ sớm hơn bưu phẩm cuối. In `Lỗi: <thông báo>` |
| Xem bảng kê chung | Không có thêm input | In danh sách giờ tăng dần và tổng số bưu phẩm cùng phép so sánh | Bưu cục rỗng không làm thay đổi danh sách; không sửa các danh sách gốc |
| Xem trong khung giờ | Giờ bắt đầu, giờ kết thúc | In các bưu phẩm trong khoảng, gồm cả hai đầu | Khoảng ngược: `Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc`; không có kết quả: `Không có bưu phẩm trong khung giờ này` |
| Thoát | Chọn `5` | In `Tạm biệt!` | Lựa chọn ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo danh sách các bưu cục và lặp menu chính.
2. Khi nhận bưu phẩm, kiểm tra số bưu cục, mã hợp lệ và duy nhất trên toàn hệ thống, giờ hợp lệ, rồi xác nhận giờ không nhỏ hơn giờ cuối của bưu cục. Chỉ sau khi mọi kiểm tra qua mới thêm bưu phẩm.
3. Khi xem bảng kê chung, bắt đầu bằng danh sách rỗng rồi trộn từng danh sách bưu cục theo thứ tự bằng `merge_two`; cộng số phép so sánh và in bảng kê.
4. Khi xem khung giờ, xác thực hai mốc, kiểm tra thứ tự, tạo bảng kê chung rồi lọc khoảng đóng `[bắt đầu, kết thúc]`.
5. Mỗi thao tác dữ liệu bắt `ValueError`, in thông báo và quay lại menu; lựa chọn 5 kết thúc chương trình.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

Mã giả:

```text
kết_quả = []
tổng_so_sánh = 0
với từng bưu cục theo thứ tự:
    kết_quả, so_sánh = merge_two(kết_quả, danh_sách_bưu_cục)
    tổng_so_sánh += so_sánh
trả kết_quả, tổng_so_sánh
```

Lưu đồ dạng chữ: `Bắt đầu -> kết quả rỗng, số so sánh 0 -> còn bưu cục? -> trộn kết quả với bưu cục kế tiếp -> cộng số so sánh -> lặp; nếu hết thì trả kết quả và tổng`.

Chạy tay dữ liệu mẫu:

| Bước | Bảng kê sau khi trộn | So sánh bước này | Tổng |
|---|---|---:|---:|
| Khởi đầu + Cầu Giấy | VP1001 07:10, VP1004 08:40, VP1007 10:05 | 0 | 0 |
| Thêm Hà Đông | VP1001 07:10, VP1002 07:10, VP1004 08:40, VP1005 09:00, VP1007 10:05 | 4 | 4 |
| Thêm Long Biên | VP1003 06:55, VP1001 07:10, VP1002 07:10, VP1004 08:40, VP1006 08:40, VP1005 09:00, VP1007 10:05, VP1008 11:30 | 7 | 11 |

Kết quả cuối có 8 bưu phẩm và tổng cộng 11 phép so sánh.

## 4. Quy định cùng giờ

Trong `merge_two`, mỗi lần so sánh giờ dùng `left[i][0] <= right[j][0]`. Khi giờ bằng nhau, lấy phần tử từ `left` trước. Vì `merge_all` trộn lần lượt theo thứ tự bưu cục, bảng kê đang có chứa các bưu cục đến trước; do đó thứ tự bưu cục ban đầu được giữ khi trùng giờ, kể cả khi kết quả đã qua nhiều bước trộn.

## 5. Chi phí khi có k bưu cục

Với k bưu cục, mỗi có m bưu phẩm, trộn tuần tự sẽ chép tổng cộng xấp xỉ `m(2 + 3 + ... + k) = O(k²m)` phần tử, tức cỡ `k²·m/2`. Thời gian trộn cũng tối đa cùng bậc này; ở đây bộ đếm chỉ tính phép so sánh giữa hai giờ khi cả hai danh sách còn phần tử. Có thể giảm lượng công việc bằng cách trộn theo cặp nhiều vòng (merge theo cây cân bằng), thay vì nối lần lượt vào danh sách tích lũy.
