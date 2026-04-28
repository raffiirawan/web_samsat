# SamsatGo Landing Page

Landing page untuk aplikasi SamsatGo - layanan samsat online.

## Struktur Folder

```
.
├── app.py                  # File utama Flask
├── templates/
│   └── index.html         # Template HTML
├── static/
│   ├── css/
│   │   └── style.css      # File CSS
│   └── images/            # Folder untuk gambar
│       ├── logo.png
│       ├── officer1.png
│       ├── officer2.png
│       ├── officer3.png
│       ├── officer4.png
│       ├── google-play.png
│       ├── app-store.png
│       ├── samsatgo-logo.png
│       ├── service1-7.png
│       ├── cara1-4.png
│       ├── news-main.jpg
│       ├── news1-4.jpg
│       └── map.jpg
└── README.md
```

## Cara Menjalankan

1. Aktifkan virtual environment:
```bash
source ~/Documents/pens/venv-python-all/bin/activate
```

2. Jalankan aplikasi Flask:
```bash
python app.py
```

3. Buka browser dan akses:
```
http://127.0.0.1:5000
```

## Catatan

- Pastikan semua gambar sudah ditempatkan di folder `static/images/`
- Design sudah responsive untuk mobile dan desktop
- Untuk modifikasi UI, edit file `static/css/style.css` dan `templates/index.html`

## Fitur

- Hero section dengan informasi utama
- Layanan unggulan SAMSAT GO
- Section berita
- Informasi kontak dan peta lokasi
- WhatsApp floating button
- Responsive design
- Social media links
