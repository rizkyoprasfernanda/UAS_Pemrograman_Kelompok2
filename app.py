
from flask import Flask, render_template, abort
import requests  # Impor pustaka requests untuk API request

app = Flask(__name__)

# Fungsi untuk mengambil data produk dari API
def get_products_from_api():
    # URL API
    url = 'https://fakestoreapi.com/products'
    try:
        # Mengambil data dari API
        response = requests.get(url)
        
        # Cek status code dan tampilkan log
        print(f"Status Code: {response.status_code}")
        response.raise_for_status()  # Pastikan tidak ada error HTTP

        if response.status_code == 200:
            print("Data berhasil diambil dari API")
            return response.json()  # Mengembalikan data dalam bentuk JSON
        else:
            print(f"Error: {response.status_code}")
            return []  # Jika status bukan 200, kembalikan list kosong
    except requests.exceptions.RequestException as e:
        # Menangani error dalam koneksi API
        print(f"Error saat mengambil data dari API: {e}")
        return []  # Kembalikan list kosong jika terjadi error

# Ambil data produk dari API
products = get_products_from_api()

@app.route('/')
def home():
    return render_template('index.html', products=products)

# 1. Route untuk Halaman Detail
@app.route('/produk/<int:product_id>')
def product_detail(product_id):
    # Mencari produk yang ID-nya cocok
    product = next((p for p in products if p['id'] == product_id), None)
    if product is None:
        return abort(404) # Tampilkan halaman error jika ID tidak ketemu
    return render_template('detail.html', product=product)




# 5. Route Halaman Cara Belanja
@app.route('/cara-belanja')
def cara_belanja():
    return render_template('cara_belanja.html')

# 6. Route Halaman Konfirmasi Pembayaran
@app.route('/konfirmasi-pembayaran')
def konfirmasi_pembayaran():
    return render_template('konfirmasi.html')

if __name__ == '__main__':
    app.run(debug=True)
