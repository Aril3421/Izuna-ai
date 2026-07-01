"""
Izuna - AI Chatbot by MIRZA (versi Flask/Python)
==================================================

Server ini hanya bertugas menyajikan tampilan web Izuna. Pemanggilan ke
Gemini API tetap dilakukan langsung dari browser (JavaScript), jadi server
ini ringan dan tidak butuh library berat seperti 'google-generativeai'.

Cara pakai:
1. pip install flask   (lewat menu Pip di Pydroid3)
2. Jalankan file ini (tombol Run di Pydroid3)
3. Buka browser di HP, akses: http://127.0.0.1:5000
4. Masukkan Gemini API key kamu di popup yang muncul
"""

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    print("=" * 50)
    print(" Izuna server berjalan.")
    print(" Buka browser dan akses: http://127.0.0.1:5000")
    print(" Tekan CTRL+C atau Stop di Pydroid3 untuk menghentikan.")
    print("=" * 50)
    app.run(host="0.0.0.0", port=5000, debug=False)