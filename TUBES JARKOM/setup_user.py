import pymysql
import bcrypt

def buat_user_baru():
    try:
        # Koneksi ke database
        conn = pymysql.connect(
            host="localhost",
            user="pythonuser",
            password="py123",
            database="login_db"
        )
        cursor = conn.cursor()

        # Input dari pengguna
        username = input("Masukkan username baru: ").strip()
        password = input("Masukkan password baru: ").strip()

        # Validasi input
        if not username or not password:
            print(" Username dan password tidak boleh kosong.")
            return

        # Cek apakah username sudah ada
        cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
        if cursor.fetchone():
            print(" Username sudah ada di database.")
            return

        # Enkripsi password
        hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        # Simpan user baru ke database
        query = "INSERT INTO users (username, password) VALUES (%s, %s)"
        cursor.execute(query, (username, hashed_password.decode()))
        conn.commit()

        print("User berhasil ditambahkan ke database dengan password terenkripsi.")

    except pymysql.MySQLError as e:
        print(f" Gagal koneksi atau query MySQL: {e}")
    except Exception as e:
        print(f" Error umum: {e}")
    finally:
        if 'conn' in locals() and conn.open:
            cursor.close()
            conn.close()

if __name__ == "__main__":
    buat_user_baru()
