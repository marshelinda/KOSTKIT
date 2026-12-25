from database import SessionLocal
import models

CATEGORIES = [
    "Room Essentials",
    "Kitchen & Dining",
    "Cleaning Supplies",
    "Storage & Organizer",
]

# nama, kategori, kondisi, harga, stok, gambar, deskripsi
PRODUCTS = [
    ("Storage Organizer", "Storage & Organizer", "New", 85000, 15,
     "https://images.unsplash.com/photo-1598300056393-4aac492f4344?w=600",
     "Organizer praktis untuk menyimpan berbagai perlengkapan kamar kos agar lebih rapi dan teratur."),
    ("Minimalist Desk Lamp", "Room Essentials", "Pre-loved", 55000, 3,
     "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=600",
     "Lampu meja minimalis untuk membantu aktivitas belajar dan bekerja di kamar kos."),
    ("Kitchen Utensils Set", "Kitchen & Dining", "New", 75000, 12,
     "https://images.unsplash.com/photo-1556911220-bff31c812dba?w=600",
     "Peralatan dapur praktis untuk memenuhi kebutuhan memasak sehari-hari."),
    ("Cleaning Brush Set", "Cleaning Supplies", "New", 35000, 20,
     "https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=600",
     "Satu set perlengkapan kebersihan untuk menjaga kamar kos tetap bersih."),
    ("Foldable Storage Shelf", "Storage & Organizer", "Pre-loved", 65000, 2,
     "https://images.unsplash.com/photo-1595428774223-ef52624120d2?w=600",
     "Rak penyimpanan lipat yang praktis dan hemat ruang untuk kamar kos."),
    ("Dining Plate Set", "Kitchen & Dining", "New", 45000, 10,
     "https://images.unsplash.com/photo-1603199506016-b9a594b593c0?w=600",
     "Set perlengkapan makan untuk kebutuhan sehari-hari."),
]


def run():
    db = SessionLocal()
    try:
        # Hapus data uji lama (produk, kategori, dan pesanan percobaan)
        db.query(models.OrderItem).delete()
        db.query(models.Order).delete()
        db.query(models.Product).delete()
        db.query(models.Category).delete()
        db.commit()

        ids = {}
        for name in CATEGORIES:
            cat = models.Category(name=name)
            db.add(cat)
            db.flush()
            ids[name] = cat.id

        for name, cat, cond, price, stock, img, desc in PRODUCTS:
            db.add(models.Product(
                name=name, description=desc, price=price, stock=stock,
                image_url=img, condition=cond, category_id=ids[cat],
            ))
        db.commit()
        print("Seed selesai")
    finally:
        db.close()


if __name__ == "__main__":
    run()