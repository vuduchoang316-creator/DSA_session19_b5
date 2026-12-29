# Phân tích lỗi: thứ tự gọi khách lên xe

## 1. Chạy tay mã hiện tại

| Vòng | `app` còn lại | `counter` còn lại | Cặp so sánh | `result` |
|---|---|---|---|---|
| 1 | `[("07:05","V512"), ("07:20","V430"), ("08:00","V601")]` | `[("07:40","V220"), ("09:10","V305")]` | `("07:05","V512") <= ("07:05","V108")` → False (chọn `V108`) | `["V108"]` |
| 2 | `[("07:20","V430"), ("08:00","V601")]` | `[("07:40","V220"), ("09:10","V305")]` | `("07:05","V512") <= ("07:40","V220")` → True (chọn `V512`) | `["V108", "V512"]` |
| 3 | `[("08:00","V601")]` | `[("07:40","V220"), ("09:10","V305")]` | `("07:20","V430") <= ("07:40","V220")` → True (chọn `V430`) | `["V108", "V512", "V430"]` |
| 4 | `[("08:00","V601")]` | `[("09:10","V305")]` | `("08:00","V601") <= ("07:40","V220")` → False (chọn `V220`) | `["V108", "V512", "V430", "V220"]` |
| 5 | `[]` | `[("09:10","V305")]` | `("08:00","V601") <= ("09:10","V305")` → True (chọn `V601`) | `["V108", "V512", "V430", "V220", "V601"]` |

**Hai vòng `for` cuối:**
- Vòng `for time, code in app:` thứ nhất: `app` đã rỗng (`[]`) nên không thêm phần tử nào.
- Vòng `for time, code in app:` thứ hai (viết nhầm `app` thay cho `counter`): `app` vẫn rỗng nên tiếp tục không thêm phần tử nào. Kết quả `("09:10", "V305")` trong `counter` bị bỏ sót, `result` chỉ có 5 vé.

## 2. Lỗi cùng giờ đặt

Lỗi cùng giờ đặt là do trong bài đi so sánh 2 tupple , khi mà so sánh 2 tupple thì nó sẽ so sánh các thành phần bên trong , với bài này thì nó trùng nhau cùng khung giờ là 07:05 nên nó đi so sánh đến 2 mã , mà mã trên là v512 , mã dưới là v108 xét theo so sánh 2 string thì mã dưới nhỏ hơn nên nó được thêm vào trước .

## 3. Lỗi bỏ sót khách

Lỗi bỏ sót khách ở đây là do bài dùng 2 vòng lặp bị trùng nhau , vòng trên cũng kiểm tra app mà dưới cũng kiểm tra app nên bỏ sót counter 

## 4. Lỗi sửa list vào và cách dùng chỉ số

Lỗi này là do dùng pop(0) mỗi lần mà pop() thì nó lấy luôn giá trị đó ra khỏi list và thêm vào result dẫn tới  khi kiểm tra xem bán được bao nhiêu vé thì bị lỗi 

## 5. Lỗi ứng với bước nào

Lỗi ứng với nhiều bước , ở lỗi giờ đặt ứng với bước kiểm tra đầu tiên là điều kiện để so sánh giờ , tiếp đến là bước thêm giá trị vào trong danh sách rỗng được khởi tạo , bước tiếp theo là lỗi sai điều kiện vòng lặp bị trùng 

## 6. Số phép so sánh và độ phức tạp

số phép so sánh là 5 , độ phức tạp ở đây nó sẽ là  O(n+m)

## 7. Nếu đổi quy định cùng giờ

Chỉ cần sửa **đúng 1 ký tự** trong điều kiện `if app[i][0] <= counter[j][0]:` bằng cách **bỏ dấu `=`**, thành:

```python
if app[i][0] < counter[j][0]:
```

Khi giờ đặt bằng nhau (`app[i][0] == counter[j][0]`), phép `<` cho `False` nên chương trình đi vào nhánh `else` và lấy `counter[j][1]` (khách quầy lên trước).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| **Một nguồn rỗng:**<br>`app = []`, `counter = [("07:00", "V101"), ("08:00", "V102")]` | `['V101', 'V102']` | `['V101', 'V102']` |
| **Cùng giờ ở đầu hai list:**<br>`app = [("07:05", "V512")]`, `counter = [("07:05", "V108")]` | `['V512', 'V108']` | `['V512', 'V108']` |
| **Quầy còn nhiều vé khi ứng dụng hết:**<br>`app = [("06:00", "V501")]`, `counter = [("07:00", "V101"), ("08:00", "V102"), ("09:00", "V103")]` | `['V501', 'V101', 'V102', 'V103']` | `['V501', 'V101', 'V102', 'V103']` |
| **Ứng dụng còn nhiều vé khi quầy hết:**<br>`app = [("06:00", "V501"), ("07:00", "V502"), ("08:00", "V503")]`, `counter = [("06:30", "V101")]` | `['V501', 'V101', 'V502', 'V503']` | `['V501', 'V101', 'V502', 'V503']` |
