# Phân tích và thiết kế: Giỏ hàng Hasaki

## 1. Input / Output

| **Chức năng** | **Dữ liệu nhập (kiểu)** | **Kết quả in ra khi hợp lệ** | **Thông báo trong các bẫy** |
|---|---|---|---|
| 1. Xem giỏ | Không có | Hiển thị danh sách SKU và số lượng theo thứ tự thêm lần đầu. Ví dụ: `SRM0101 x2, TONER22 x1` | Không có lỗi. |
| 2. Thêm sản phẩm | Chuỗi dạng `SKU xSỐ` | Thêm sản phẩm mới hoặc cộng số lượng nếu SKU đã tồn tại. Ví dụ: `Giỏ có SRM0101 x5.` | Sai định dạng: `Dòng sản phẩm sai dạng: <dòng>`. Vượt quá 50: `Mỗi sản phẩm tối đa 50 cái: <SKU>`. |
| 3. Bỏ sản phẩm | Chuỗi SKU | Xóa SKU khỏi giỏ hàng nếu tồn tại. | `Giỏ không có <SKU>` nếu SKU không tồn tại. |
| 4. Dán nhiều dòng | Chuỗi chứa nhiều dòng sản phẩm, phân cách bằng dấu chấm phẩy (`;`) | Kiểm tra toàn bộ dữ liệu, sau đó thêm hoặc cộng số lượng cho tất cả sản phẩm hợp lệ. | Nếu có bất kỳ dòng sai định dạng hoặc vượt quá 50, từ chối toàn bộ thao tác, giỏ hàng không thay đổi. |
| 5. Đo bộ nhớ | Không có; sử dụng n = 1.000, 10.000, 100.000 | Hiển thị dung lượng bộ nhớ của list, set và dict bằng `sys.getsizeof()`. | Không có lỗi. |
| 6. Thoát | Lựa chọn `6` | In thông báo kết thúc chương trình. | Nếu lựa chọn không thuộc 1–6, thông báo lựa chọn không hợp lệ và hiển thị lại menu. |

### Các trường hợp dữ liệu cần kiểm tra

- SKU không phân biệt chữ hoa, chữ thường: `srm0101` được chuẩn hóa thành `SRM0101`.
- SKU phải có từ 4 đến 10 ký tự, chỉ gồm chữ cái và chữ số.
- Số lượng phải là số nguyên từ 1 đến 50.
- Nếu tổng số lượng của một SKU vượt quá 50, từ chối thao tác và giữ nguyên số lượng cũ.
- Dòng thiếu ký tự `x`, SKU quá ngắn, chứa ký tự đặc biệt, số lượng bằng 0, lớn hơn 50 hoặc là số thập phân đều không hợp lệ.
- Dòng rỗng trong thao tác dán nhiều dòng cũng bị từ chối.
- Khi dán nhiều dòng, nếu có một dòng lỗi thì không sản phẩm nào được cập nhật.

## 2. Luồng chương trình

### 2.1. Khởi tạo

- Tạo giỏ hàng bằng kiểu dữ liệu `dict`.
- Dữ liệu ban đầu:
  - `SRM0101: 2`
  - `TONER22: 1`
- Hiển thị menu chính gồm 6 chức năng.

### 2.2. Xử lý từng chức năng

**Chức năng 1 – Xem giỏ hàng**

1. Duyệt qua các cặp khóa và giá trị trong dict.
2. Hiển thị SKU và số lượng theo thứ tự thêm lần đầu.
3. Không làm thay đổi dữ liệu giỏ hàng.

**Chức năng 2 – Thêm sản phẩm**

1. Nhận chuỗi sản phẩm từ người dùng.
2. Kiểm tra định dạng và chuẩn hóa SKU thành chữ in hoa.
3. Kiểm tra số lượng có nằm trong khoảng 1–50 không.
4. Nếu SKU đã tồn tại, cộng số lượng mới vào số lượng cũ.
5. Nếu tổng vượt quá 50, từ chối và giữ nguyên giỏ hàng.
6. Nếu SKU chưa tồn tại, thêm SKU mới vào cuối dict.

**Chức năng 3 – Bỏ sản phẩm**

1. Nhận SKU cần xóa.
2. Chuẩn hóa SKU thành chữ in hoa.
3. Kiểm tra SKU có tồn tại trong dict không.
4. Nếu tồn tại, xóa sản phẩm.
5. Nếu không tồn tại, thông báo `Giỏ không có <SKU>`.

**Chức năng 4 – Dán nhiều dòng từ bảng tính**

1. Nhận chuỗi chứa nhiều dòng, phân cách bằng dấu chấm phẩy.
2. Tách chuỗi thành các dòng sản phẩm.
3. Kiểm tra định dạng, SKU và số lượng của tất cả các dòng.
4. Tạo một bản sao giỏ hàng để thử cập nhật.
5. Cộng dồn số lượng các SKU trùng nhau trên bản sao.
6. Nếu phát hiện bất kỳ lỗi nào, hủy thao tác và giữ nguyên giỏ hàng ban đầu.
7. Nếu tất cả hợp lệ, thay thế giỏ hàng ban đầu bằng kết quả đã cập nhật.

**Chức năng 5 – Đo bộ nhớ**

1. Khởi tạo các bộ dữ liệu có kích thước 1.000, 10.000 và 100.000 phần tử.
2. Sử dụng `sys.getsizeof()` để đo kích thước vùng chứa của list, set và dict.
3. In kết quả thành bảng.
4. Không tính dung lượng bộ nhớ của các đối tượng phần tử bên trong.

**Chức năng 6 – Thoát**

- Kết thúc vòng lặp menu và chương trình.

### 2.3. Mã giả tổng quát

```text
BẮT ĐẦU

    Khởi tạo giỏ hàng:
        SRM0101 = 2
        TONER22 = 1

    LẶP:
        Hiển thị menu
        Nhập lựa chọn

        NẾU lựa chọn = 1:
            Hiển thị giỏ hàng

        NẾU lựa chọn = 2:
            Nhập sản phẩm
            Kiểm tra dữ liệu
            Thêm hoặc cộng số lượng
            Thông báo kết quả

        NẾU lựa chọn = 3:
            Nhập SKU
            Kiểm tra tồn tại
            Xóa sản phẩm hoặc thông báo lỗi

        NẾU lựa chọn = 4:
            Nhập nhiều dòng
            Kiểm tra toàn bộ dữ liệu
            NẾU tất cả hợp lệ:
                Cập nhật giỏ hàng
            NGƯỢC LẠI:
                Giữ nguyên giỏ hàng

        NẾU lựa chọn = 5:
            Đo bộ nhớ list, set, dict
            In bảng kết quả

        NẾU lựa chọn = 6:
            Thoát vòng lặp

        NẾU lựa chọn không hợp lệ:
            Thông báo lỗi

KẾT THÚC
```

## 3. Số đo bộ nhớ trên máy của bạn

Sử dụng `sys.getsizeof()` trong Python để đo dung lượng vùng chứa của list, set và dict.

Bảng số liệu tham khảo theo Python 3.13 của đề bài:

| **n** | **list (byte)** | **set (byte)** | **dict (byte)** |
|---:|---:|---:|---:|
| 1.000 | 8.856 | 32.984 | 26.032 |
| 10.000 | 85.176 | 524.504 | 207.616 |
| 100.000 | 800.984 | 4.194.520 | 3.844.864 |

*Lưu ý: Số liệu thực tế có thể khác nhau tùy phiên bản Python và hệ điều hành. Các số liệu trên là số liệu tham khảo từ máy soạn đề, không phải kết quả đo trực tiếp trên máy cá nhân.*

## 4. Dict so với list các cặp

| **Tiêu chí** | **List các cặp (SKU, số lượng)** | **Dict (SKU: số lượng)** |
|---|---|---|
| Tìm sản phẩm | O(n) | O(1) trung bình |
| Thêm sản phẩm mới | O(n) nếu phải kiểm tra trùng | O(1) trung bình |
| Cập nhật số lượng | O(n) để tìm SKU | O(1) trung bình |
| Xóa sản phẩm | O(n) | O(1) trung bình |
| Giữ thứ tự thêm | Có | Có |
| Bộ nhớ | Thường thấp hơn | Thường cao hơn |

**Vì sao sử dụng dict?**

- Dict lưu dữ liệu theo cặp khóa – giá trị, trong đó SKU là khóa và số lượng là giá trị.
- Khi thêm sản phẩm, dict sử dụng cơ chế băm (hash) để tìm kiếm khóa, giúp kiểm tra sản phẩm trùng với độ phức tạp trung bình O(1).
- Từ Python 3.7, dict đảm bảo duy trì thứ tự chèn khóa.
- Khi cập nhật SKU đã tồn tại, vị trí của khóa không thay đổi.
- Khi thêm SKU mới, khóa được đặt ở cuối dict.

Ngược lại, với list các cặp, chương trình phải duyệt từng phần tử để tìm SKU trùng. Khi số lượng sản phẩm tăng lên hàng nghìn hoặc hàng chục nghìn, thời gian tìm kiếm sẽ tăng đáng kể.

## 5. Đánh đổi bộ nhớ và tốc độ

Từ bảng số liệu có thể thấy:

| **n** | **Set so với list** | **Dict so với list** |
|---:|---:|---:|
| 1.000 | Khoảng 3,73 lần | Khoảng 2,94 lần |
| 10.000 | Khoảng 6,16 lần | Khoảng 2,44 lần |
| 100.000 | Khoảng 5,24 lần | Khoảng 4,80 lần |

Set và dict sử dụng nhiều bộ nhớ hơn list, nhưng đổi lại khả năng tìm kiếm và cập nhật dữ liệu nhanh hơn đáng kể.

**Đánh giá:**

Trong bài toán giỏ hàng Hasaki, sử dụng dict là lựa chọn hợp lý vì:

- Giỏ hàng thường xuyên phải kiểm tra sản phẩm trùng.
- Số lượng sản phẩm có thể lên đến hàng chục nghìn.
- Cần cộng dồn số lượng nhanh chóng.
- Cần giữ thứ tự thêm sản phẩm lần đầu để khách dễ đối chiếu.
- Giới hạn 50 sản phẩm được kiểm tra trực tiếp khi cập nhật.

Với yêu cầu xử lý 100.000 lần thêm vào giỏ hàng có 20.000 sản phẩm trong vòng 2 giây, việc sử dụng thêm bộ nhớ để đổi lấy tốc độ là hoàn toàn đáng giá.

**Kết luận:** Dict phù hợp hơn list các cặp đối với bài toán giỏ hàng Hasaki vì cung cấp khả năng tìm kiếm, thêm và cập nhật trung bình O(1), đồng thời giữ được thứ tự thêm sản phẩm. Đây là sự đánh đổi hợp lý giữa bộ nhớ và hiệu năng.