# 🖨️ Aydin Print Drop (Web Studio & Hotspot 5GHz)

Sistem Web Upload Pintar & Hotspot Wi-Fi 5GHz untuk Percetakan & Studio Foto **Aydin Print** di Linux Aurora / Fedora Atomic / Ubuntu.

---

## 📱 Preview Antarmuka (UI/UX)

Anda dapat melihat tampilan antarmuka web sebelum menjalankannya di PC:

### 1. Panel Pelanggan (Mobile-First Experience)
> Tampilan wizard ramah smartphone dengan 4 kategori sentuh instan (*Fotocopy, Pas Foto, Aksesoris Akrilik, & Poster*), cropper foto mandiri, dan hitungan estimasi biaya transparan.

<p align="center">
  <img src="docs/screenshots/client_mobile.png" alt="Panel Pelanggan Mobile" width="380" style="border-radius:16px; box-shadow: 0 8px 30px rgba(0,0,0,0.5);" />
</p>

---

### 2. Panel Admin (Desktop Studio & POS Control)
> Dashboard desktop kasir lengkap dengan **Split View Antrian Order**, **Live Preview PDF**, **Editor Garis Pojok (Cut Marks)**, serta **Kalkulator HPP Tinta & Kertas**.

<p align="center">
  <img src="docs/screenshots/admin_dashboard.png" alt="Panel Admin POS Studio" width="95%" style="border-radius:12px; box-shadow: 0 8px 30px rgba(0,0,0,0.5);" />
</p>

---

## ⚡ Fitur Utama

### 1. Pelanggan (Web Client)
- **Wizard Kategori Depan**:
  - 📄 **Fotocopy & Dokumen**: File PDF/Word/Gambar, pilihan warna (Color / Hitam-Putih), cetak 1 sisi atau bolak-balik (Duplex), rangkap copy.
  - 📸 **Pas Foto & Cetak Foto**: Preset resmi (2x3, 3x4, 4x6, 2R, 4R) dan Custom mm. Dilengkapi **Interactive Canvas Cropper** (Zoom, Geser, Putar).
  - 🎁 **Cetak Aksesoris**: Gantungan Kunci Akrilik bolak-balik, ID Card, Pin, Laminasi & Jilid.
  - 🖼️ **Poster & Stiker**: Kertas A3 / A4 Glossy & tebal.
- **Smart Template Auto Layout**: Otomatis menyusun foto ke lembar cetak siap print dengan presisi tinggi.
- **Estimasi Biaya Transparan**: Menghitung otomatis biaya cetak & aksesoris secara *live*.

### 2. Admin & Kasir (`/admin`)
- **Live Order Preview Tab (Split-View)**:
  - Antrian pesanan masuk otomatis di sisi kiri.
  - Preview dokumen / layout PDF langsung di sisi kanan browser tanpa perlu unduh file manual.
- **Editor PDF & Fitur Garis Pojok (Cut Marks)**:
  - Terdapat tombol pengaturan untuk **menghilangkan garis hitam pojok** (*None / Borderless*), atau memilih mode garis pojok halus (*Corner Marks*), maupun bingkai penuh (*Border*).
  - Ganti ukuran kertas (A4, 4R, F4) atau kuantitas secara langsung dengan 1-klik **⚡ Render Ulang PDF**.
- **Master Tinta (Hitung Modal per ml)**:
  - Input harga per botol dan isi botol (ml), sistem otomatis menghitung **Modal Riil per ml** (*cost per ml*).
- **Master Kertas (Auto HPP per Lembar)**:
  - Input harga 1 rim/pack dan jumlah lembar, sistem otomatis menghitung modal dasar per lembar dan profit margin.
- **Master Aksesoris & Toko**:
  - Kelola persentase keuntungan, tarif listrik per kWh, dan pembulatan harga otomatis ke kelipatan Rp 500.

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
