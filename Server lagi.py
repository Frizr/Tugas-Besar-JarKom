import socket
import base64
import pymysql
import bcrypt
from datetime import datetime

# Konfigurasi server
host = 'localhost'
port = 8080

# Fungsi validasi login
def cek_kredensial(auth_header):
    try:
        decoded = base64.b64decode(auth_header).decode()
        username, password = decoded.split(":", 1)

        conn = pymysql.connect(
            host='localhost',
            user='pythonuser',
            password='py123',
            database='login_db'
        )
        cursor = conn.cursor()
        cursor.execute("SELECT password FROM users WHERE username=%s", (username,))
        row = cursor.fetchone()
        conn.close()

        if row:
            hashed_pw = row[0].encode()
            return bcrypt.checkpw(password.encode(), hashed_pw)

        return False
    except Exception as e:
        print(f" Error validasi login: {e}")
        return False

# Fungsi logging
def tulis_log(alamat, method, path, status):
    waktu = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_line = f"[{waktu}] {alamat[0]}:{alamat[1]} - {method} {path} - {status}\n"
    with open("log_server.txt", "a") as f:
        f.write(log_line)

# Mulai socket server
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((host, port))
server_socket.listen(1)
print(f" Server berjalan di http://{host}:{port}")

while True:
    koneksi, alamat = server_socket.accept()
    request = koneksi.recv(1024).decode()

    if not request:
        koneksi.close()
        continue

    baris = request.split('\r\n')
    permintaan = baris[0]

    try:
        method, path, _ = permintaan.split()
    except ValueError:
        koneksi.close()
        continue

    # Cek Authorization header
    auth_header = ""
    for b in baris:
        if b.startswith("Authorization:"):
            try:
                auth_header = b.split(" ")[2]
            except IndexError:
                auth_header = ""

    # Validasi login dengan bcrypt
    if not cek_kredensial(auth_header):
        status = "401 Unauthorized"
        response = (
            "HTTP/1.1 401 Unauthorized\r\n"
            "WWW-Authenticate: Basic\r\n"
            "\r\n"
            "401 Unauthorized"
        )
        koneksi.send(response.encode())
        koneksi.close()
        tulis_log(alamat, method, path, status)
        continue

    # Respons berdasarkan metode
    if method == 'GET':
        teks_pesan = "Selamat Datang Wahai Pria Sigma, Anda Telah Berhasil Masuk!"
        warna_background = "#0f2027, #203a43, #2c5364"
        font = "'Trebuchet MS', sans-serif"
        warna_partikel = [
        "255, 99, 71",
        "255, 215, 0",
        "30, 144, 255",
        "0, 255, 127",
        "255, 105, 180"
        ]

        isi = f"""
        <html>
        <head>
        <title>Login Sukses</title>
        <style>
            html, body {{
                margin: 0;
                padding: 0;
                overflow: hidden;
                height: 100%;
                background: radial-gradient(circle at bottom, {warna_background});
                font-family: {font};
                color: white;
            }}

            #message {{
                position: absolute;
                top: 50%;
                width: 100%;
                text-align: center;
                font-size: 2rem;
                font-weight: bold;
                opacity: 0;
                transition: opacity 2s ease-in-out;
            }}

            canvas {{
                display: block;
            }}
        </style>
        </head>
        <body>
        <canvas id="fireworks"></canvas>
        <div id="message">{teks_pesan}</div>

        <script>
            const canvas = document.getElementById('fireworks');
            const ctx = canvas.getContext('2d');
            let w = canvas.width = window.innerWidth;
            let h = canvas.height = window.innerHeight;

            window.addEventListener('resize', () => {{
                w = canvas.width = window.innerWidth;
                h = canvas.height = window.innerHeight;
            }});

            function random(min, max) {{
                return Math.random() * (max - min) + min;
            }}

            class Particle {{
                constructor(x, y, color, velX, velY, size, life) {{
                    this.x = x;
                    this.y = y;
                    this.color = color;
                    this.velX = velX;
                    this.velY = velY;
                    this.size = size;
                    this.life = life;
                    this.opacity = 1;
                }}

                update() {{
                    this.x += this.velX;
                    this.y += this.velY;
                    this.velY += 0.02;
                    this.opacity -= 0.01;
                    this.life--;
                }}

                draw() {{
                    ctx.beginPath();
                    ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
                    ctx.fillStyle = `rgba(${{this.color}}, ${{this.opacity}})`;
                    ctx.fill();
                }}

                isDead() {{
                    return this.life <= 0 || this.opacity <= 0;
                }}
            }}

            let particles = [];
            const colors = {warna_partikel};

            function explode(x, y) {{
                const color = colors[Math.floor(Math.random() * colors.length)];
                for (let i = 0; i < 100; i++) {{
                    let angle = Math.random() * 2 * Math.PI;
                    let speed = Math.random() * 5;
                    particles.push(new Particle(
                        x, y, color,
                        Math.cos(angle) * speed,
                        Math.sin(angle) * speed,
                        2, 100
                    ));
                }}
            }}

            let time = 0;
            let shownMessage = false;

            function animate() {{
                ctx.fillStyle = 'rgba(0, 0, 0, 0.2)';
                ctx.fillRect(0, 0, w, h);

                particles = particles.filter(p => !p.isDead());
                for (let p of particles) {{
                    p.update();
                    p.draw();
                }}

                if (time % 50 === 0 && time < 250) {{
                    explode(random(0.3 * w, 0.7 * w), random(0.3 * h, 0.5 * h));
                }}

                if (time === 300 && !shownMessage) {{
                    document.getElementById("message").style.opacity = 1;
                    shownMessage = true;
                }}

                time++;
                requestAnimationFrame(animate);
            }}

            animate();
        </script>
    </body>
    </html>
    """

    elif method == 'POST':
        isi = "<html><body><h1>Data POST diterima!</h1></body></html>"
    else:
        isi = "<html><body><h1>Metode tidak didukung</h1></body></html>"

    status = "200 OK"
    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/html\r\n"
        f"Content-Length: {len(isi)}\r\n"
        "\r\n"
        + isi
    )

    koneksi.send(response.encode())
    koneksi.close()
    tulis_log(alamat, method, path, status)
