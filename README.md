# API_ke_toan
Develop accounting software

# lệnh trên python
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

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
