# API_ke_toan
Develop accounting software

SECRET_KEY=$*(ct^h&5y_xs#a*5n1)wt*9tjul2tsmw%gxa#(6!-cs!wkvgt

# lệnh trên python
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip freeze > requirements.txt


python manage.py check
python manage.py runserver

python manage.py createsuperuser

python manage.py startapp core

python manage.py makemigrations partners
python manage.py migrate

pip install django djangorestframework python-dotenv pymysql cryptography

# superuser
ID: trung2
Pass: 123456

# Git
git add .
git commit -m "feat: register Company in admin"
git push origin main

git clone https://github.com/<username>/API_ke_toan.git

git status
git diff

git pull #kéo dữ liệu về
git branch #danh sách các branch
git merge main

# quy trình làm
git pull origin main      # đầu buổi: lấy code mới
git status                # kiểm tra sạch chưa
# ... làm việc ...
git status
git diff                  # xem lại mình đã sửa gì
git add .
git commit -m "feat: ..."
git push origin main      # cuối bước: đẩy lên

# Cấu trúc chung của 1 app
partners/
├── __init__.py
├── apps.py
├── admin/
│   ├── __init__.py
│   ├── partner_group.py
│   └── partner.py
├── models/
│   ├── __init__.py          # file tổng
│   ├── partner_group.py
│   └── partner.py
├── serializers/
│   ├── __init__.py          # file tổng
│   ├── partner_group.py
│   └── partner.py
├── views/
│   ├── __init__.py          # file tổng
│   ├── partner_group.py
│   └── partner.py
├── services/                # logic nghiệp vụ phức tạp (khi cần)
│   ├── __init__.py
│   └── partner.py
├── filters/                 # django-filter (khi cần)
│   ├── __init__.py
│   └── partner.py
├── tests/
│   ├── __init__.py
│   ├── test_partner_group.py
│   └── test_partner.py
├── migrations/
└── urls.py                  # một file là đủ

POST: tạo http://127.0.0.1:8000/api/v1/partner-groups/
{
  "code": "kh",
  "name": "Khách hàng",
  "description": "Khách hàng mua hàng"
}

POST: tạo http://127.0.0.1:8000/api/v1/partners/
{
  "code": "KH001",
  "name": "Công ty TNHH ABC",
  "group": 1,
  "tax_code": "0123456789",
  "national_id": "",
  "address": "123 Nguyễn Huệ, Q1, TP.HCM",
  "representative": "Nguyễn Văn A",
  "phone": "0901234567"
}


Việc	Method	URL
Danh sách (phân trang)	GET	/api/v1/partners/?page=1
Tìm kiếm	GET	/api/v1/partners/?search=ABC
Lọc theo nhóm	GET	/api/v1/partners/?group=1&is_active=true
Sắp xếp	GET	/api/v1/partners/?ordering=-created_at
Chi tiết	GET	/api/v1/partners/1/
Sửa một phần	PATCH	/api/v1/partners/1/ (body: {"phone": "0988888888"})
Sửa toàn bộ	PUT	/api/v1/partners/1/
Xóa	DELETE	/api/v1/partners/1/ (trả 204)


Test JWT
1) Đăng nhập: POST http://127.0.0.1:8000/api/v1/auth/login/, header Content-Type: application/json
{ "username": "trung2", "password": "123456" }


2) Gọi API có token: GET http://127.0.0.1:8000/api/v1/auth/me/, header:
Authorization: Bearer <dán access token vào đây>


3) Làm mới access: POST /api/v1/auth/refresh/, body { "refresh": "<refresh token>" } → trả access mới (và refresh mới do bật xoay vòng; hãy lưu cái mới).