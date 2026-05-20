# Tugas Besar Jaringan Komputer - Web Server TCP Socket & Autentikasi Basic dengan Enkripsi Bcrypt

Selamat datang di repositori **Tugas Besar Jaringan Komputer (Tubes Jarkom)**. Proyek ini mengimplementasikan sebuah **Web Server sederhana berbasis TCP Socket** menggunakan bahasa pemrograman Python. Server ini bertindak sebagai HTTP server minimalis yang dilengkapi dengan sistem **Basic Authentication**, integrasi basis data **MySQL**, dan pengamanan kata sandi menggunakan hashing **Bcrypt**.

Setelah autentikasi berhasil, pengguna akan disuguhkan dengan halaman web responsif yang menampilkan efek kembang api visual interaktif berbasis HTML5 Canvas & JavaScript.

---

## 🚀 Fitur Utama

- **TCP Socket HTTP Server**: Server dibangun langsung di atas protokol TCP (`socket` bawaan Python) tanpa menggunakan framework web seperti Flask atau Django.
- **HTTP Basic Authentication**: Melakukan parsing header request `Authorization: Basic <base64>` secara manual.
- **MySQL Database Integration**: Validasi kredensial pengguna secara dinamis dari basis data MySQL.
- **Bcrypt Password Hashing**: Keamanan tingkat tinggi menggunakan algoritma hashing satu arah (Bcrypt) untuk menyimpan kata sandi.
- **Interactive Success Page**: Tampilan kembang api dinamis menggunakan HTML5 Canvas dengan pesan penyambutan personal.
- **Logging Otomatis**: Setiap request dicatat ke dalam berkas `log_server.txt` beserta *waktu*, *alamat IP klien*, *metode HTTP*, *path*, dan *status response*.

---

## 🏗️ Alur Arsitektur

Berikut adalah diagram alur proses ketika klien mengakses server:

```mermaid
sequenceDiagram
    participant Klien as Browser / Client
    participant Server as Python TCP Socket Server
    participant DB as MySQL Database

    Klien->>Server: Kirim HTTP GET /
    Note over Server: Periksa header "Authorization"
    
    alt Tidak ada / Salah Kredensial
        Server-->>Klien: Response 401 Unauthorized (Minta Login)
    else Ada Kredensial (Base64)
        Server->>Server: Decode Base64 (Username:Password)
        Server->>DB: Query hash password berdasarkan username
        DB-->>Server: Return hash password
        Server->>Server: Cocokkan hash dengan bcrypt
        
        alt Validasi Gagal
            Server-->>Klien: Response 401 Unauthorized
        else Validasi Sukses
            Server-->>Klien: Response 200 OK (Halaman HTML + Kembang Api)
        end
    end
    Server->>Server: Catat log transaksi ke log_server.txt
```

---

## 🛠️ Prasyarat Sistem

Sebelum menjalankan proyek ini, pastikan sistem Anda telah memiliki:

1. **Python 3.8+** terinstal di perangkat Anda.
2. **MySQL Server** (bisa menggunakan **XAMPP**, Laragon, atau MySQL Server standalone).
3. Browser modern (Chrome, Edge, Firefox, Safari).

---

## 📦 Panduan Instalasi & Persiapan

### 1. Instalasi Library Python

Instal dependensi Python yang dibutuhkan melalui terminal/command prompt:

```bash
pip install pymysql bcrypt
```

> [!NOTE]
> - `pymysql` digunakan sebagai driver koneksi dari Python ke MySQL Database.
> - `bcrypt` digunakan untuk melakukan hashing password secara aman agar password tidak disimpan dalam teks polos (plaintext).

### 2. Konfigurasi Database MySQL

1. Jalankan MySQL Server Anda (misal lewat control panel **XAMPP** -> start **MySQL**).
2. Buka MySQL client favorit Anda (seperti phpMyAdmin, DBeaver, HeidiSQL, atau terminal MySQL).
3. Jalankan query SQL berikut untuk membuat database, tabel, dan hak akses pengguna database:

```sql
-- 1. Membuat Database
CREATE DATABASE login_db;

-- 2. Beralih ke Database
USE login_db;

-- 3. Membuat Tabel Users
CREATE TABLE users (
    username VARCHAR(100) PRIMARY KEY,
    password VARCHAR(100) NOT NULL
);

-- 4. Membuat User MySQL Khusus (sesuai konfigurasi Server.py)
CREATE USER 'pythonuser'@'localhost' IDENTIFIED BY 'py123';

-- 5. Memberikan Akses Penuh ke Database login_db untuk User Tersebut
GRANT ALL PRIVILEGES ON login_db.* TO 'pythonuser'@'localhost';
FLUSH PRIVILEGES;
```

---

## 🔑 Menambahkan Akun Pengguna Baru

Untuk mendaftarkan akun baru ke database dengan password yang otomatis terenkripsi menggunakan bcrypt, gunakan skrip registrasi interaktif yang sudah disediakan:

1. Masuk ke direktori `TUBES JARKOM`:
   ```bash
   cd "TUBES JARKOM"
   ```
2. Jalankan skrip `setup_user.py`:
   ```bash
   python setup_user.py
   ```
3. Masukkan **username baru** dan **password baru** sesuai permintaan prompt di layar.
4. Data akan langsung terenkripsi dan disimpan ke dalam tabel `users` di database Anda.

---

## 🏃‍♂️ Cara Menjalankan Web Server

Terdapat dua versi server di direktori ini:
- `Server.py` (Versi stabil default)
- `Server lagi.py` (Versi dengan penambahan opsi konfigurasi tema HTML yang lebih modular)

Untuk memulai server, jalankan perintah berikut di folder utama:

```bash
python Server.py
```
*atau jika ingin menggunakan versi variasi:*
```bash
python "Server lagi.py"
```

Jika berhasil berjalan, Anda akan melihat pesan berikut di terminal Anda:
```text
 Server berjalan di http://localhost:8080
```

---

## 🖥️ Cara Menguji Layanan

1. Buka browser Anda (misalnya Google Chrome).
2. Akses alamat server: **[http://localhost:8080](http://localhost:8080)**.
3. Browser akan mendeteksi perlunya autentikasi dan memunculkan kotak dialog login (**Basic Authentication**).
4. Masukkan **username** dan **password** yang telah Anda daftarkan sebelumnya melalui `setup_user.py`.
5. **Jika login sukses:** Anda akan diarahkan ke halaman penyambutan yang dihiasi dengan visualisasi kembang api interaktif berkualitas tinggi dan pesan:
   > *"Selamat Datang Wahai Pria Sigma, Anda Telah Berhasil Masuk!"*
6. **Jika login gagal / cancel:** Anda akan menerima halaman bertuliskan `401 Unauthorized`.

### 📝 Memeriksa Log Server
Setiap aktivitas akses akan langsung dicatat secara real-time ke berkas **`log_server.txt`** dengan format berikut:
```text
[YYYY-MM-DD HH:MM:SS] IP_Klien:Port_Klien - METHOD PATH - STATUS_HTTP
Contoh:
[2026-05-20 21:40:15] 127.0.0.1:54321 - GET / - 200 OK
[2026-05-20 21:41:02] 127.0.0.1:54330 - GET / - 401 Unauthorized
```

---

## 📁 Struktur Direktori

Berikut adalah struktur direktori proyek saat ini:

```text
TUBES JARKOM/
├── Server.py               # Main Web Server (TCP Socket & Basic Auth)
├── Server lagi.py          # Server Alternatif (Template Modular)
├── log_server.txt          # File Log Aktivitas Server (Otomatis dibuat)
└── TUBES JARKOM/           # Direktori File Cadangan & Konfigurasi
    ├── login.sql           # Schema SQL untuk membuat tabel
    ├── setup_user.py       # Utility Python untuk menambahkan user ke DB
    ├── instal.txt          # Panduan instalasi singkat library pip
    └── backup.py           # Backup/Copy file script
```

---

> [!TIP]
> **Catatan Ujian/Presentasi:**
> Web Server ini berjalan di *Application Layer* pada protokol HTTP, namun ditransmisikan langsung di atas *Transport Layer* menggunakan TCP Socket. Validasi login dilakukan secara dinamis dan aman dengan integrasi Bcrypt hashing di sisi server.
