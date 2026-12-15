# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 03
- **Họ tên:** Tăng Mạnh Khang
- **Lớp:** KS-25CNTT7
- **Link repository:** https://github.com/dsa-study-space/CNTT7_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** Python 3.11.9

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_thu_cung | O(n) | Vòng lặp duyệt qua danh sách tối đa n phần tử để tìm mã thú cưng. |
| loc_trung | O(n²) | Vòng lặp duyệt qua từng phần tử kết hợp kiểm tra toán tử `in` trên danh sách kết quả mất O(n) mỗi bước. |
| goi_het | O(n) | Vòng lặp while chạy n lần, mỗi lần gọi pop(0) trên danh sách tốn thời gian O(n). |

## 4.2. Hàng thú cưng chờ tắm

> Chấm trực tiếp trên file petjoy/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch spa có nút Hoàn tác

> Chấm trực tiếp trên file petjoy/lich_spa.py.

- [x] huy_spa
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file petjoy/lich_spa.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_spa, huy_spa xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file petjoy/de_quy.py.

### a) Mã làm cho la_doi_xung lỗi:

```py
if len(ma) == 1:
```
## b) Tên Python báo:

```
```


### c) Nguyên nhân

Hàm đệ quy gọi vô hạn lần đối với chuỗi rỗng hoặc chuỗi có độ dài chẵn (ví dụ len(ma) giảm về 0 thay vì 1), làm cạn kiệt bộ nhớ stack của Python.
