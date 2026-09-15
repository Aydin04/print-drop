# 🖨️ Aydin Print Drop (Digital Studio & Hotspot 5GHz)

Sistem Web Upload Pintar & Hotspot Wi-Fi 5GHz untuk Percetakan & Studio Foto **Aydin Print** di Linux Aurora / Fedora Atomic / Ubuntu.

---

## 🎨 Preview Antarmuka (UI/UX) — *Warm Studio Aesthetic*

Desain antarmuka telah ditingkatkan dengan palet **Warm Studio Aesthetic** (`#0c0f14` Obsidian Dark + `#f59e0b` Warm Amber Studio) dengan prinsip **WCAG Accessibility**: font besar berkontras tinggi, kartu sentuh lapang (anti-berdesakan), dan alur **Step-by-Step Wizard** yang sangat ramah bagi pelanggan lansia maupun umum.

---

### 1. Panel Pelanggan — Langkah 1: Pilih Layanan Cetak
> Tampilan kartu vertikal besar dengan deskripsi bahasa Indonesia yang jelas, icon kontras, dan indikator sentuh radio yang mudah dipahami orang tua.

<p align="center">
  <img src="docs/screenshots/client_mobile.png" alt="Langkah 1: Pilih Layanan Cetak" width="380" style="border-radius:20px; box-shadow: 0 12px 35px rgba(0,0,0,0.6);" />
</p>

---

### 2. Panel Pelanggan — Langkah 2: Upload File & Atur Cetak
> Formulir berurutan dengan label nomor 1-7 yang rapi, dropzone besar untuk upload file/kamera HP, tombol segmented tebal untuk Warna (Color/BW) dan Sisi (1 Sisi / Bolak-balik), serta struk estimasi biaya transparan.

<p align="center">
  <img src="docs/screenshots/client_upload_step.png" alt="Langkah 2: Upload File & Atur Cetak" width="380" style="border-radius:20px; box-shadow: 0 12px 35px rgba(0,0,0,0.6);" />
</p>

---

### 3. Panel Admin (Desktop Studio & POS Control)
> Dashboard kasir bernuansa studio modern dengan **Split-View**: antrian order di sisi kiri, **Live PDF Preview & Editor Garis Pojok (Cut Marks)** di sisi kanan, serta **Kalkulator HPP Tinta (/ml)**.

<p align="center">
  <img src="docs/screenshots/admin_dashboard.png" alt="Panel Admin POS Studio" width="95%" style="border-radius:14px; box-shadow: 0 12px 35px rgba(0,0,0,0.6);" />
</p>

---

### 4. Poster QR Code Meja Kasir (Universal Print-Ready A4)
> Poster meja kasir bernuansa **Warm Studio Aesthetic** dengan **QR Wi-Fi Otomatis** & **QR Web Cetak** berbadge icon vektor presisi. Siap dicetak langsung untuk ditempel di meja kasir.

<p align="center">
  <img src="docs/screenshots/qr_poster_meja.png" alt="Poster QR Code Meja Kasir" width="480" style="border-radius:16px; box-shadow: 0 12px 35px rgba(0,0,0,0.6);" />
</p>

---

## ⚡ Fitur Utama

### 1. Pelanggan (Mobile-First Web Client)
- **3-Langkah Wizard Mudah (Anti Bingung)**:
  - **Langkah 1**: Pilih kategori (*Fotocopy, Pas Foto, Aksesoris Akrilik, atau Poster*).
  - **Langkah 2**: Masukkan nama, upload file dokumen / foto, atur warna & sisi kertas.
  - **Langkah 3**: Kirim pesanan ke kasir & dapatkan total estimasi biaya otomatis.
- **Ramah Lansia & Pemula**: Tombol sentuh minimal 52px, teks kontras tinggi, instruksi bahasa Indonesia yang ramah tanpa istilah teknis yang membingungkan.
- **Interactive Canvas Cropper**: Zoom, geser, dan putar foto sendiri sebelum dicetak.
- **Smart Auto Layout**: Menyusun pas foto ke template lembar cetak siap print secara otomatis.

### 2. Admin & Kasir (`/admin`)
- **Live Order Preview Tab (Split-View)**:
  - Notifikasi pesanan baru masuk secara instan.
  - Preview file PDF / gambar langsung di dalam browser kasir tanpa harus buka file manager.
- **Editor PDF & Fitur Garis Pojok (Cut Marks)**:
  - Pilihan untuk **menghilangkan garis hitam pojok** (*None / Clean Borderless*), atau memakai garis potong halus (*Corner Marks*).
  - Ubah ukuran kertas (A4, 4R, F4, A5) atau kuantitas dan lakukan **⚡ Render Ulang PDF** dalam 1 klik.
- **Master Tinta (Auto Modal per ml)**:
  - Input harga beli botol dan volume botol (ml), sistem otomatis menghitung **Biaya Riil per ml** (*cost per ml*).
- **Master Kertas (Auto HPP per Lembar)**:
  - Input harga rim/pack dan isi lembar, modal per lembar dan profit margin dihitung otomatis.
- **Master Aksesoris, Printer, & Margin Toko**:
  - Kelola harga modal gantungan kunci akrilik, casing ID card, jilid, serta tarif listrik dan pembulatan harga otomatis ke kelipatan Rp 500.

### 3. Hotspot Wi-Fi 5GHz Otomatis (Qualcomm Atheros QCA9377)
- SSID: `AYDIN-PRINT` (Password: `aydinprint`)
- Otomatis aktif saat PC menyala (*autoconnect*).
- Kecepatan hingga 433 Mbps untuk transfer foto/dokumen ukuran besar instan tanpa kuota internet.

---

## 🚀 Cara Pemasangan di PC Linux (Cukup 1 Baris)

Buka terminal di Linux Aurora / Fedora / Ubuntu, lalu jalankan:

```bash
curl -sSL https://raw.githubusercontent.com/Aydin04/print-drop/main/install.sh | bash
```

---

## 💻 Menjalankan Manual untuk Pengujian / Development

```bash
git clone https://github.com/Aydin04/print-drop.git
cd print-drop
pip install -r requirements.txt
python3 app.py
```

Buka di browser:
- **Pelanggan**: `http://localhost:5000`
- **Admin**: `http://localhost:5000/admin`
