# Sistem Diagnosis Penyakit Ternak 🐄  
Aplikasi web sederhana berbasis Flask untuk membantu peternak dan petugas kesehatan hewan melakukan diagnosis awal penyakit berdasarkan gejala.

---

## 🚀 Fitur Utama
- Login & Register (role: peternak & petugas)
- Diagnosis penyakit berdasarkan gejala yang dipilih
- Data penyakit tersimpan langsung di file Python
- Halaman dashboard berbeda untuk tiap role
- Sistem session Flask untuk menyimpan hasil diagnosis
- UI modern bergaya **Glassmorphism** menggunakan CSS murni (tanpa bootstrap/tailwind)

---

## 📦 Teknologi yang Digunakan
- **Python**
- **Flask**
- **HTML + CSS (Glassmorphism)**
- **JSON (untuk menyimpan data user)**

---

## 📁 Struktur Folder
project/
│
├── app.py
├── users.json
│
├── static/
│ └── css/
│ └── style.css
│
└── templates/
├── index.html
├── login.html
├── register.html
├── diagnosis.html
├── diagnosis_result.html
├── dashboard_peternak.html
└── dashboard_petugas.html

---

## ▶️ Cara Menjalankan
1. Install flask:
    pip install flask
2. Jalankan server:
    python app.py
3. Akses di browser:


---

## 📝 Catatan
Proyek ini dirancang sebagai contoh aplikasi diagnosis sederhana dan dapat dikembangkan menjadi sistem yang lebih lengkap seperti:
- database MySQL/PostgreSQL  
- manajemen data ternak  
- penambahan machine learning untuk diagnosis otomatis  