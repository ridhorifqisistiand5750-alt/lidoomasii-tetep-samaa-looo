# Theater of Memories

Aplikasi galeri kenangan bergaya bioskop menggunakan Python + Streamlit.

## Fitur
- Tema bioskop dengan tirai merah dan layar teater.
- Rol film horizontal yang bergerak berulang.
- Maksimal 10 foto dengan pesan masing-masing.
- Upload musik latar sendiri.
- Tombol mulai, jeda/lanjut, dan musik on/off.
- Dapat dibuka dari browser laptop maupun Android.

## 1. Persiapan
Pastikan Python 3.10 atau lebih baru sudah terpasang.

Buka terminal di folder proyek, lalu buat virtual environment (opsional tetapi disarankan):

### Windows
```bash
py -m venv .venv
.venv\Scripts\activate
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Instal library
```bash
pip install -r requirements.txt
```

## 3. Jalankan aplikasi
```bash
streamlit run app.py
```
Aplikasi akan terbuka di browser, biasanya pada `http://localhost:8501`.

## 4. Cara menggunakan
1. Buka panel kiri.
2. Upload 10 foto (JPG, JPEG, PNG, atau WEBP).
3. Ubah kata-kata untuk setiap foto.
4. Upload musik latar (MP3, WAV, OGG, atau M4A).
5. Tekan **MULAI PERTUNJUKAN**.
6. Gunakan tombol jeda dan musik sesuai kebutuhan.

Browser dapat memblokir autoplay. Karena itu, musik mulai setelah tombol pertunjukan ditekan.

## 5. Upload ke GitHub
1. Buat repository baru di https://github.com/new.
2. Beri nama misalnya `theater-of-memories`.
3. Pilih Public atau Private sesuai kebutuhan.
4. Upload `app.py`, `requirements.txt`, dan `README.md`.
5. Klik **Commit changes**.

Jangan mengunggah foto atau musik pribadi ke repository publik. Upload media langsung dari aplikasi saat digunakan.

## 6. Hosting gratis dengan Streamlit Community Cloud
1. Buka https://share.streamlit.io/ dan login menggunakan GitHub.
2. Klik **Create app**.
3. Pilih repository `theater-of-memories`.
4. Branch: `main`.
5. Main file path: `app.py`.
6. Klik **Deploy**.
7. Tunggu proses instalasi selesai. Streamlit akan memberikan URL aplikasi.

Catatan:
- Hosting gratis memiliki batas sumber daya dan kebijakan penggunaan yang dapat berubah.
- File foto dan musik yang diunggah diproses untuk sesi aplikasi; jangan menganggap aplikasi ini sebagai penyimpanan permanen.
- Untuk foto pribadi, gunakan repository private dan jangan membagikan URL aplikasi kepada orang yang tidak diinginkan. Aplikasi contoh ini belum memiliki sistem login/password.
