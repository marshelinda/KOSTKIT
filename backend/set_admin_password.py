import getpass
import sys

import models
from auth import hash_password
from database import SessionLocal

email = input("Email akun: ").strip()
password = getpass.getpass("Password baru (tidak terlihat saat diketik): ")
confirm = getpass.getpass("Ulangi password baru: ")

if len(password) < 8:
    sys.exit("Password minimal 8 karakter.")
if password != confirm:
    sys.exit("Kedua password tidak sama.")

db = SessionLocal()
try:
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        sys.exit("Akun dengan email itu tidak ditemukan.")
    user.password_hash = hash_password(password)
    db.commit()
    print("Password berhasil diganti untuk", email)
finally:
    db.close()