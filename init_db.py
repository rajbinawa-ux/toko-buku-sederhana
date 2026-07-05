import sys
import os

# Paksa Python untuk membaca folder utama project Anda saat ini
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

# Baru lakukan import setelah path ditambahkan
from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    db.create_all()
    
    existing_user = User.query.filter_by(username='admin').first()
    
    if not existing_user:
        admin = User(
            username='admin',
            password=generate_password_hash('admin123'),
            role='admin' # disesuaikan dengan models Anda jika perlu kolom role
        )
        db.session.add(admin)
        db.session.commit()
        print("Admin berhasil dibuat!")

print("Database siap digunakan!")
print("Login: admin / admin123")