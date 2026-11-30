# Học Phần 9 (Python Django) — Dự Án VietWander

Chuỗi 6 sản phẩm thực hành nối tiếp tuần tự xây dựng **Website & Blog Du lịch VietWander** bằng HTML5, CSS3, Python Django và Bootstrap 5.

## Cấu Trúc Thư Mục

- `Bai1/` — Giao diện tĩnh HTML5 & CSS3 (`index.html`, `style.css`, `images/`).
- `Bai2/` — Khởi tạo Project Django `mysite` và trang chào mừng.
- `Bai3/` — Tạo Web App `myhome`, định tuyến `/`, `/myhome/`, `/mien-bac/`, `/mien-trung/`, `/mien-nam/`, `/lien-he/`.
- `Bai4/` — Kế thừa giao diện `templates/pages/base.html` (`{% extends %}`, `{% block %}`) và kiểm thử chống XSS (`myhome/tests.py`).
- `Bai5/` — Trang chi tiết `/diem-den/<slug>/` và cấu hình triển khai Cloud Server (`Procfile`, `requirements.txt`, `runtime.txt`, `ALLOWED_HOSTS`).
- `Bai6/` — Hoàn thiện Blog Du lịch với `static/` (`STATIC_URL`, `STATICFILES_DIRS`, `{% load static %}`) và Bootstrap 5 Grid 12 cột.
- `Tai-Lieu-Giang-Day/` — Bộ 6 file Word (`.docx`) giáo án 5E & cẩm nang giảng dạy code chi tiết dành cho **Giáo viên** (có hình ảnh minh họa trang web & hướng dẫn kiểm thử).
- `Tai-Lieu-Hoc-Sinh/` — Bộ 6 file Word (`.docx`) tài liệu thực hành từng bước dành cho **Học sinh** (có hình ảnh sản phẩm mẫu, thử thách & hướng dẫn học sinh tự test).
- `Tai-Lieu-Goc/` — Bộ tài liệu tham khảo gốc ban đầu.

## Yêu Cầu Môi Trường

- Python 3.10+
- Cài đặt Django:
  ```powershell
  pip install django
  ```

## Hướng Dẫn Chạy & Kiểm Thử

Mở Terminal tại thư mục gốc của dự án và kiểm thử tuần tự từng bài. Nhấn **`Ctrl + C`** để dừng server trước khi chuyển sang bài kế tiếp.

### Bài 1: Giao diện HTML5 & CSS3
```powershell
start Bai1/index.html
```
Kiểm tra khối tiêu điểm *Vịnh Hạ Long* và 3 khối điểm đến nhỏ xếp ngang trên trình duyệt.

### Bài 2: Xin chào Python Django
```powershell
python Bai2/manage.py runserver
```
Mở `http://127.0.0.1:8000/` kiểm tra trang chào mừng.

### Bài 3: Web giới thiệu Ba Miền với Django
```powershell
python Bai3/manage.py runserver
```
Kiểm tra các đường dẫn `/`, `/myhome/`, `/mien-bac/`, `/mien-trung/`, `/mien-nam/`, `/lien-he/` và thử một đường dẫn bất kỳ không tồn tại để kiểm tra mã lỗi `404`.

### Bài 4: My Layout & TestCase chống XSS
```powershell
python Bai4/manage.py test myhome
python Bai4/manage.py runserver
```
Kiểm tra giao diện kế thừa `base.html`; tại `/lien-he/` gửi thử `<script>alert(1)</script>` để kiểm chứng cơ chế tự động chống XSS.

### Bài 5: Hệ thống Server
```powershell
python Bai5/manage.py test myhome
python Bai5/manage.py runserver
```
Từ trang chủ bấm vào từng địa danh kiểm tra `/diem-den/vinh-ha-long/` và đối chiếu `Procfile`, `requirements.txt`, `runtime.txt`.

### Bài 6: Thiết kế Blog bằng Bootstrap (Hoàn thiện)
```powershell
python Bai6/manage.py test myhome
python Bai6/manage.py runserver
```
Kiểm tra `/static/css/bootstrap.css`, ô tìm kiếm từ khóa, bộ lọc vùng miền, nút thả tim bài viết, gửi bình luận chi tiết và thu phóng trình duyệt (`Ctrl + Shift + M`) kiểm tra lưới Bootstrap 12 cột Responsive.
