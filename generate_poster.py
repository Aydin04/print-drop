import os
import qrcode
from PIL import Image, ImageDraw, ImageFont

def get_font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf" if bold else "/usr/share/fonts/truetype/freefont/FreeSans.ttf"
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_printer_vector(draw, x, y, size, color="#f59e0b"):
    """Menggambar icon printer vektor murni yang presisi simetris di tengah"""
    w = size
    h = int(size * 0.7)
    # Body printer
    draw.rounded_rectangle([(x, y + int(h * 0.28)), (x + w, y + int(h * 0.95))], radius=5, fill=color)
    # Kertas atas
    draw.rounded_rectangle([(x + int(w * 0.2), y), (x + int(w * 0.8), y + int(h * 0.35))], radius=3, fill="#ffffff")
    # Slot kertas bawah
    draw.rectangle([(x + int(w * 0.16), y + int(h * 0.52)), (x + int(w * 0.84), y + int(h * 0.72))], fill="#111827")
    # Kertas keluar
    draw.rectangle([(x + int(w * 0.26), y + int(h * 0.62)), (x + int(w * 0.74), y + int(h * 0.92))], fill="#e5e7eb")

def draw_wifi_vector(draw, center_x, center_y, size, color="#38bdf8"):
    """
    Menggambar icon Wi-Fi vektor yang benar-benar berpusat simetris di (center_x, center_y).
    """
    # Busur sinyal atas memiliki tinggi total ~size * 0.85
    # Posisi titik dasar (dot) diatur sedemikian rupa sehingga visual center berada tepat di (center_x, center_y)
    dot_y = center_y + int(size * 0.28)
    r_dot = max(3, int(size * 0.11))
    
    # 1. Titik Dasar Wi-Fi (Base Dot)
    draw.ellipse([(center_x - r_dot, dot_y - r_dot), (center_x + r_dot, dot_y + r_dot)], fill=color)

    # 2. Gelombang Sinyal 1 (Tengah) & 2 (Atas)
    arc_widths = max(3, int(size * 0.10))
    radii = [int(size * 0.36), int(size * 0.58)]
    for r in radii:
        bbox = [
            center_x - r,
            dot_y - r,
            center_x + r,
            dot_y + r
        ]
        draw.arc(bbox, start=215, end=325, fill=color, width=arc_widths)

def create_styled_qr(data, primary_color="#111827", accent_color="#d97706", icon_type="print", box_size=12):
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box_size,
        border=2
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    base_img = qr.make_image(fill_color=primary_color, back_color="white").convert("RGBA")
    w, h = base_img.size

    # Card background putih bersih dengan border halus
    qr_card = Image.new("RGBA", (w + 40, h + 40), "#ffffff")
    draw = ImageDraw.Draw(qr_card)
    draw.rounded_rectangle([(4, 4), (w + 36, h + 36)], radius=22, outline="#cbd5e1", width=2)
    qr_card.paste(base_img, (20, 20), base_img)

    # Center Badge Studio
    center_sz = int(w * 0.23)
    cx = (w + 40 - center_sz) // 2
    cy = (h + 40 - center_sz) // 2
    
    center_badge = Image.new("RGBA", (center_sz, center_sz), (0, 0, 0, 0))
    cb_draw = ImageDraw.Draw(center_badge)
    cb_draw.rounded_rectangle([(0, 0), (center_sz - 1, center_sz - 1)], radius=14, fill="#ffffff", outline=accent_color, width=3)
    cb_draw.rounded_rectangle([(4, 4), (center_sz - 5, center_sz - 5)], radius=10, fill="#151a22")
    
    # Render Icon Presisi Tepat di Titik Pusat Badge
    badge_mid_x = center_sz // 2
    badge_mid_y = center_sz // 2
    icon_w = int(center_sz * 0.58)

    if icon_type == "wifi":
        draw_wifi_vector(cb_draw, badge_mid_x, badge_mid_y, icon_w, color="#38bdf8")
    else:
        ix = badge_mid_x - icon_w // 2
        iy = badge_mid_y - int(icon_w * 0.7) // 2
        draw_printer_vector(cb_draw, ix, iy, icon_w, color="#f59e0b")

    qr_card.paste(center_badge, (cx, cy), center_badge)
    return qr_card

def generate_posters(output_path=None):
    if not output_path:
        app_dir = os.path.expanduser("~/PrintDrop")
        os.makedirs(app_dir, exist_ok=True)
        output_path = os.path.join(app_dir, "POSTER_MEJA_AYDIN_PRINT.png")

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    # Resolusi Tinggi A4 Poster Meja
    W, H = 1240, 1754
    poster = Image.new("RGB", (W, H), "#0c0f14")
    draw = ImageDraw.Draw(poster)

    # Garis Aksen Emas Studio di Atas
    draw.rectangle([(0, 0), (W, 16)], fill="#d97706")

    # Frame Utama Studio (#151a22)
    draw.rounded_rectangle([(36, 40), (W - 36, H - 40)], radius=32, fill="#151a22", outline="#242c3b", width=3)

    # Fonts
    f_brand = get_font(54, bold=True)
    f_subbrand = get_font(21, bold=True)
    f_step_tag = get_font(18, bold=True)
    f_step_title = get_font(27, bold=True)
    f_step_desc = get_font(20, bold=False)
    f_badge = get_font(21, bold=True)
    f_footer = get_font(19, bold=False)

    # Header Brand
    draw.text((W // 2, 110), "AYDIN PRINT", fill="#ffffff", anchor="mm", font=f_brand)
    draw.text((W // 2, 168), "STUDIO CETAK DIGITAL • SCAN QR UNTUK KIRIM FILE DARI HP", fill="#f59e0b", anchor="mm", font=f_subbrand)

    # QR Generation
    wifi_data = "WIFI:S:AYDIN-PRINT;T:WPA;P:aydinprint;;"
    qr_wifi_img = create_styled_qr(wifi_data, primary_color="#0f172a", accent_color="#f59e0b", icon_type="wifi", box_size=11)
    
    web_data = "http://10.42.0.1:5000"
    qr_web_img = create_styled_qr(web_data, primary_color="#0f172a", accent_color="#10b981", icon_type="print", box_size=11)

    card_w = W - 140
    card_h = 590
    card_x = 70
    qr_sz_target = 410

    # ================= BOX 1: WI-FI =================
    y1 = 230
    draw.rounded_rectangle([(card_x, y1), (card_x + card_w, y1 + card_h)], radius=24, fill="#1c232f", outline="#b45309", width=2)
    
    # Tag Badge
    draw.rounded_rectangle([(card_x + 36, y1 - 18), (card_x + 340, y1 + 22)], radius=12, fill="#d97706")
    draw.text((card_x + 188, y1 + 2), "LANGKAH 1 : KONEK WI-FI", fill="#000000", anchor="mm", font=f_step_tag)

    # Paste QR Wi-Fi
    qr_w_res = qr_wifi_img.resize((qr_sz_target, qr_sz_target), Image.Resampling.LANCZOS)
    poster.paste(qr_w_res, (card_x + 40, y1 + 80), qr_w_res)

    # Instructions Wi-Fi
    tx = card_x + 480
    draw.text((tx, y1 + 80), "1. Buka Kamera / Pemindai QR", fill="#ffffff", font=f_step_title)
    draw.text((tx, y1 + 125), "Arahkan kamera HP ke kode QR di samping", fill="#94a3b8", font=f_step_desc)

    draw.text((tx, y1 + 190), "2. Ketuk 'Hubungkan ke Wi-Fi'", fill="#38bdf8", font=f_step_title)
    
    # Box Info Wi-Fi
    draw.rounded_rectangle([(tx, y1 + 245), (tx + 540, y1 + 380)], radius=16, fill="#121722", outline="#2b3548", width=1)
    draw.text((tx + 24, y1 + 270), "Nama Wi-Fi :", fill="#94a3b8", font=f_badge)
    draw.text((tx + 180, y1 + 270), "AYDIN-PRINT", fill="#ffffff", font=f_badge)
    draw.text((tx + 24, y1 + 320), "Password    :", fill="#94a3b8", font=f_badge)
    draw.text((tx + 180, y1 + 320), "aydinprint", fill="#34d399", font=f_badge)

    draw.text((tx, y1 + 420), "⚡ Wi-Fi 5GHz Sangat Cepat • Tanpa Kuota Internet", fill="#f59e0b", font=f_step_desc)
    draw.text((tx, y1 + 465), "Langsung terhubung ke sistem cetak kasir", fill="#64748b", font=f_step_desc)

    # ================= BOX 2: WEB CETAK =================
    y2 = 875
    draw.rounded_rectangle([(card_x, y2), (card_x + card_w, y2 + card_h)], radius=24, fill="#1c232f", outline="#059669", width=2)

    # Tag Badge
    draw.rounded_rectangle([(card_x + 36, y2 - 18), (card_x + 360, y2 + 22)], radius=12, fill="#10b981")
    draw.text((card_x + 198, y2 + 2), "LANGKAH 2 : BUKA WEB CETAK", fill="#000000", anchor="mm", font=f_step_tag)

    # Paste QR Web
    qr_u_res = qr_web_img.resize((qr_sz_target, qr_sz_target), Image.Resampling.LANCZOS)
    poster.paste(qr_u_res, (card_x + 40, y2 + 80), qr_u_res)

    # Instructions Web
    draw.text((tx, y2 + 80), "1. Scan QR / Buka Browser HP", fill="#ffffff", font=f_step_title)
    draw.text((tx, y2 + 125), "Alamat Web: http://10.42.0.1:5000", fill="#34d399", font=f_step_title)

    draw.text((tx, y2 + 190), "2. Pilih Menu Layanan Cetak:", fill="#ffffff", font=f_step_title)
    draw.text((tx, y2 + 235), "• [1] Fotocopy & Dokumen (PDF / Word)", fill="#e2e8f0", font=f_step_desc)
    draw.text((tx, y2 + 275), "• [2] Pas Foto & Cetak Foto (2x3, 3x4, 4x6)", fill="#e2e8f0", font=f_step_desc)
    draw.text((tx, y2 + 315), "• [3] Aksesoris Gantungan Kunci Akrilik", fill="#e2e8f0", font=f_step_desc)
    draw.text((tx, y2 + 355), "• [4] Poster & Kertas Tebal / Stiker", fill="#e2e8f0", font=f_step_desc)

    draw.text((tx, y2 + 420), "3. Masukkan Nama & Klik 'Kirim Pesanan'", fill="#f59e0b", font=f_step_title)
    draw.text((tx, y2 + 465), "Biaya dihitung otomatis • Duduk manis menunggu", fill="#94a3b8", font=f_step_desc)

    # ================= FOOTER =================
    draw.text((W // 2, 1560), "Setelah kirim file, silakan sebutkan nama Anda ke Kasir Aydin Print.", fill="#e2e8f0", anchor="mm", font=f_badge)
    draw.text((W // 2, 1610), "File Anda diproses aman secara otomatis dengan kualitas cetak presisi tinggi.", fill="#64748b", anchor="mm", font=f_footer)

    poster.save(output_path, "PNG", quality=95)
    print(f"Poster Mewah Tersimpan di: {output_path}")

    # Generate juga preview web format docs
    docs_poster = os.path.join(os.path.dirname(__file__), "docs", "screenshots", "qr_poster_meja.png")
    os.makedirs(os.path.dirname(docs_poster), exist_ok=True)
    poster.save(docs_poster, "PNG", quality=95)
    print(f"Docs Preview Tersimpan di: {docs_poster}")
    return output_path

if __name__ == "__main__":
    generate_posters()
