import os
import re
import json
import time
from datetime import datetime
from flask import Flask, request, render_template, jsonify, send_from_directory
from database import load_db, save_db
from pdf_generator import generate_photo_layout_pdf, PAGE_SIZES

app = Flask(__name__, template_folder="templates", static_folder="static")
BASE_DIR = os.path.expanduser("~/Hasil_Print")
os.makedirs(BASE_DIR, exist_ok=True)

@app.route("/")
def index():
    db = load_db()
    return render_template("index.html", db=db)

@app.route("/admin")
def admin():
    db = load_db()
    return render_template("admin.html", db=db)

@app.route("/api/config", methods=["GET"])
def get_config():
    return jsonify(load_db())

@app.route("/api/config", methods=["POST"])
def update_config():
    new_data = request.json
    if new_data:
        # Recalculate cost_per_ml for inks if bottle_price or volume_ml provided
        if "inks" in new_data and isinstance(new_data["inks"], list):
            for ink in new_data["inks"]:
                bp = float(ink.get("bottle_price", 0))
                vol = float(ink.get("volume_ml", 1))
                if vol > 0:
                    ink["cost_per_ml"] = round(bp / vol, 2)
        save_db(new_data)
        return jsonify({"status": "success", "message": "Pengaturan & Master Data berhasil disimpan!"})
    return jsonify({"status": "error", "message": "Data tidak valid"}), 400

@app.route("/api/calculate-price", methods=["POST"])
def calculate_price():
    data = request.json or {}
    db = load_db()
    
    mode = data.get("mode", "document")  # 'document' or 'photo_custom'
    quantity = max(1, int(data.get("quantity", 1)))
    paper_id = int(data.get("paper_id", 1))
    color_mode = data.get("color_mode", "COLOR")  # 'COLOR' or 'BW'
    duplex = bool(data.get("duplex", False))
    accessory_id = data.get("accessory_id")
    
    papers = db.get("papers", [])
    paper = next((p for p in papers if p["id"] == paper_id), papers[0] if papers else None)
    if not paper:
        return jsonify({"error": "Kertas tidak ditemukan"}), 400
        
    base_price = paper.get("base_selling_price_color", 1000) if color_mode == "COLOR" else paper.get("base_selling_price_bw", 500)
    
    # Duplex logic
    if duplex:
        duplex_pct = paper.get("duplex_extra_percent", 80)
        unit_print_price = base_price * (1.0 + (duplex_pct / 100.0))
    else:
        unit_print_price = base_price

    # Accessory calculation
    accessory_price_total = 0
    accessory_name = None
    if accessory_id:
        accs = db.get("accessories", [])
        acc = next((a for a in accs if a["id"] == accessory_id), None)
        if acc:
            accessory_price_total = acc.get("selling_price", 0) * quantity
            accessory_name = acc.get("name")

    if mode == "photo_custom":
        photo_w_mm = float(data.get("photo_w_mm", 28))
        photo_h_mm = float(data.get("photo_h_mm", 38))
        sheets_needed = math_sheets(paper, photo_w_mm, photo_h_mm, quantity)
        print_cost_total = sheets_needed * unit_print_price
    else:
        sheets_needed = quantity
        print_cost_total = sheets_needed * unit_print_price

    total_raw = print_cost_total + accessory_price_total
    
    # Rounding
    round_to = db.get("settings", {}).get("round_price_to", 500)
    if round_to > 0:
        total_price = int(((total_raw + round_to - 1) // round_to) * round_to)
    else:
        total_price = int(total_raw)

    return jsonify({
        "total_price": total_price,
        "print_cost_total": int(print_cost_total),
        "accessory_price_total": int(accessory_price_total),
        "accessory_name": accessory_name,
        "sheets_needed": sheets_needed,
        "unit_print_price": int(unit_print_price)
    })

def math_sheets(paper, w_mm, h_mm, qty):
    cols = max(1, int(paper["width_mm"] / (w_mm + 3)))
    rows = max(1, int(paper["height_mm"] / (h_mm + 3)))
    fits = max(1, cols * rows)
    return (qty + fits - 1) // fits

@app.route("/upload", methods=["POST"])
def upload():
    db = load_db()
    nama = request.form.get("nama", "").strip()
    if not nama:
        return jsonify({"error": "Nama tidak boleh kosong"}), 400

    clean_nama = re.sub(r'[/\:*?"<>|]', "", nama).strip() or "Pelanggan"
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    folder_name = f"{timestamp}_{clean_nama}"
    order_dir = os.path.join(BASE_DIR, folder_name)
    os.makedirs(order_dir, exist_ok=True)

    mode = request.form.get("mode", "document")
    color_mode = request.form.get("color_mode", "COLOR")
    duplex = request.form.get("duplex", "false") == "true"
    quantity = max(1, int(request.form.get("quantity", 1)))
    paper_id = int(request.form.get("paper_id", 1))
    accessory_id = request.form.get("accessory_id", None)
    catatan = request.form.get("catatan", "")
    total_price = request.form.get("total_price", "0")
    cut_marks = request.form.get("cut_marks", "none")  # none, corner, border, full

    papers = db.get("papers", [])
    paper = next((p for p in papers if p["id"] == paper_id), papers[0] if papers else {"name": "HVS A4", "size": "A4"})

    accessories = db.get("accessories", [])
    accessory = next((a for a in accessories if a["id"] == accessory_id), None) if accessory_id else None

    saved_files = []
    generated_pdf = None
    photo_meta = {}

    uploaded_files = request.files.getlist("files")

    if mode == "photo_custom" and uploaded_files and uploaded_files[0].filename:
        file = uploaded_files[0]
        ext = os.path.splitext(file.filename)[1] or ".jpg"
        orig_img_path = os.path.join(order_dir, f"original_foto{ext}")
        file.save(orig_img_path)
        saved_files.append(os.path.basename(orig_img_path))

        photo_w_mm = float(request.form.get("photo_w_mm", 28))
        photo_h_mm = float(request.form.get("photo_h_mm", 38))
        crop_json = request.form.get("crop_data", None)
        crop_data = json.loads(crop_json) if crop_json else None

        pdf_name = f"TEMPLATE_PRINT_{int(photo_w_mm)}x{int(photo_h_mm)}_{quantity}pcs.pdf"
        out_pdf_path = os.path.join(order_dir, pdf_name)
        
        acc_name = accessory["name"] if accessory else None
        generate_photo_layout_pdf(
            output_pdf_path=out_pdf_path,
            photo_image_path=orig_img_path,
            photo_w_mm=photo_w_mm,
            photo_h_mm=photo_h_mm,
            quantity=quantity,
            paper_size_key=paper.get("size", "A4"),
            cut_marks=cut_marks,
            accessory_name=acc_name,
            crop_data=crop_data
        )
        generated_pdf = pdf_name
        photo_meta = {
            "photo_w_mm": photo_w_mm,
            "photo_h_mm": photo_h_mm,
            "crop_data": crop_data,
            "cut_marks": cut_marks,
            "original_file": os.path.basename(orig_img_path)
        }
    else:
        # Document mode
        for f in uploaded_files:
            if f.filename:
                safe_name = os.path.basename(f.filename)
                target_path = os.path.join(order_dir, safe_name)
                f.save(target_path)
                saved_files.append(safe_name)

    # Generate STRUK_PESANAN.txt
    struk_content = f"""==================================================
              AYDIN PRINT — NOTA ORDER
==================================================
Waktu         : {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
Nama Pemesan  : {nama}
Mode Cetak    : {'Foto / Template Kustom' if mode == 'photo_custom' else 'Dokumen / Fotocopy'}
Jumlah / Qty  : {quantity} pcs/copy
Kertas        : {paper['name']}
Mode Warna    : {color_mode}
Duplex (B-B)  : {'Ya (Bolak-Balik)' if duplex else 'Tidak (1 Sisi)'}
Aksesoris     : {accessory['name'] if accessory else '-'}
Garis Pojok   : {cut_marks}
Catatan       : {catatan if catatan else '-'}
--------------------------------------------------
ESTIMASI TOTAL: Rp {int(float(total_price)):,}
==================================================
File Masuk:
"""
    for sf in saved_files:
        struk_content += f"- {sf}\n"
    if generated_pdf:
        struk_content += f"- [PDF SIAP PRINT]: {generated_pdf}\n"

    with open(os.path.join(order_dir, "STRUK_PESANAN.txt"), "w", encoding="utf-8") as f:
        f.write(struk_content)

    order_meta = {
        "nama": nama,
        "timestamp": timestamp,
        "folder": folder_name,
        "mode": mode,
        "quantity": quantity,
        "color_mode": color_mode,
        "duplex": duplex,
        "paper_id": paper.get("id", 1),
        "paper_name": paper['name'],
        "paper_size": paper.get("size", "A4"),
        "accessory_name": accessory['name'] if accessory else None,
        "catatan": catatan,
        "total_price": int(float(total_price)),
        "files": saved_files,
        "generated_pdf": generated_pdf,
        "photo_meta": photo_meta
    }

    with open(os.path.join(order_dir, "ORDER_DATA.json"), "w", encoding="utf-8") as f:
        json.dump(order_meta, f, indent=2)

    return jsonify({
        "status": "success",
        "folder": folder_name,
        "total_price": int(float(total_price)),
        "files_count": len(saved_files),
        "generated_pdf": generated_pdf
    })

@app.route("/api/orders", methods=["GET"])
def get_orders():
    orders = []
    if os.path.exists(BASE_DIR):
        for fld in sorted(os.listdir(BASE_DIR), reverse=True):
            fld_path = os.path.join(BASE_DIR, fld)
            json_path = os.path.join(fld_path, "ORDER_DATA.json")
            if os.path.isdir(fld_path) and os.path.exists(json_path):
                try:
                    with open(json_path, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        data["folder"] = fld
                        orders.append(data)
                except Exception:
                    pass
    return jsonify(orders[:100])

@app.route("/api/orders/<folder>/regenerate-pdf", methods=["POST"])
def regenerate_order_pdf(folder):
    """
    Endpoint khusus Admin untuk mengedit langsung pengaturan PDF:
    - Menghilangkan / menambah garis pojok hitam (cut_marks: none, corner, border, full)
    - Mengubah ukuran kertas (A4, 4R, F4)
    - Mengubah ukuran foto (lebar x tinggi dlm mm)
    - Mengubah quantity
    """
    order_dir = os.path.join(BASE_DIR, folder)
    json_path = os.path.join(order_dir, "ORDER_DATA.json")
    if not os.path.exists(json_path):
        return jsonify({"status": "error", "message": "Order tidak ditemukan"}), 404

    with open(json_path, "r", encoding="utf-8") as f:
        order_meta = json.load(f)

    data = request.json or {}
    cut_marks = data.get("cut_marks", "none")
    paper_size = data.get("paper_size", order_meta.get("paper_size", "A4"))
    photo_w_mm = float(data.get("photo_w_mm", order_meta.get("photo_meta", {}).get("photo_w_mm", 28)))
    photo_h_mm = float(data.get("photo_h_mm", order_meta.get("photo_meta", {}).get("photo_h_mm", 38)))
    quantity = int(data.get("quantity", order_meta.get("quantity", 1)))
    include_header = bool(data.get("include_header", True))

    # Cari file foto original
    orig_file = order_meta.get("photo_meta", {}).get("original_file")
    if not orig_file:
        for f in order_meta.get("files", []):
            if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
                orig_file = f
                break
    
    if not orig_file or not os.path.exists(os.path.join(order_dir, orig_file)):
        return jsonify({"status": "error", "message": "File foto original tidak ditemukan di folder pesanan"}), 400

    orig_path = os.path.join(order_dir, orig_file)
    crop_data = order_meta.get("photo_meta", {}).get("crop_data")

    # Generate new PDF filename
    pdf_name = f"TEMPLATE_PRINT_{int(photo_w_mm)}x{int(photo_h_mm)}_{quantity}pcs.pdf"
    out_pdf_path = os.path.join(order_dir, pdf_name)

    total_pages = generate_photo_layout_pdf(
        output_pdf_path=out_pdf_path,
        photo_image_path=orig_path,
        photo_w_mm=photo_w_mm,
        photo_h_mm=photo_h_mm,
        quantity=quantity,
        paper_size_key=paper_size,
        cut_marks=cut_marks,
        accessory_name=order_meta.get("accessory_name"),
        crop_data=crop_data,
        include_header=include_header
    )

    # Update metadata
    order_meta["generated_pdf"] = pdf_name
    order_meta["paper_size"] = paper_size
    order_meta["quantity"] = quantity
    if "photo_meta" not in order_meta:
        order_meta["photo_meta"] = {}
    order_meta["photo_meta"]["cut_marks"] = cut_marks
    order_meta["photo_meta"]["photo_w_mm"] = photo_w_mm
    order_meta["photo_meta"]["photo_h_mm"] = photo_h_mm
    order_meta["photo_meta"]["original_file"] = orig_file

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(order_meta, f, indent=2)

    return jsonify({
        "status": "success",
        "message": f"PDF berhasil di-regenerate ({total_pages} halaman) dengan mode garis: '{cut_marks}'!",
        "generated_pdf": pdf_name,
        "pdf_url": f"/download/{folder}/{pdf_name}?t={int(time.time())}"
    })

@app.route("/download/<path:folder>/<path:filename>")
def download_file(folder, filename):
    return send_from_directory(os.path.join(BASE_DIR, folder), filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, threaded=True)
