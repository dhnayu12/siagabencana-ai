from flask import Flask, request, Response, stream_with_context, jsonify
from chatbot import buat_sesi, stream_reply
from bmkg import gempa_terbaru, gempa_sebagai_teks
from darurat import cek_darurat, PESAN_DARURAT

app = Flask(__name__, static_folder="static", static_url_path="")

# Menyimpan sesi chat per pengguna (selama server menyala)
SESI = {}

KATA_KUNCI_TERBARU = ["terbaru", "terkini", "barusan", "baru saja", "hari ini", "tadi"]


def ambil_sesi(session_id):
    """Ambil sesi lama, atau buat baru kalau belum ada."""
    if session_id not in SESI:
        SESI[session_id] = buat_sesi()
    return SESI[session_id]


def tambahkan_data_bmkg(pesan):
    """Jika pengguna menanyakan gempa terbaru, sisipkan data BMKG ke pesannya."""
    teks = pesan.lower()
    if "gempa" in teks and any(k in teks for k in KATA_KUNCI_TERBARU):
        data = gempa_terbaru()
        if data:
            return f"[DATA BMKG]\n{gempa_sebagai_teks(data)}\n\n[PERTANYAAN]\n{pesan}"
        return pesan + "\n\n(Catatan sistem: data BMKG sedang tidak bisa diakses. Sampaikan ini ke pengguna dan sarankan membuka situs BMKG.)"
    return pesan


@app.route("/")
def beranda():
    return app.send_static_file("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    pesan = (data.get("message") or "").strip()
    session_id = data.get("session_id") or "default"

    if not pesan:
        return jsonify({"error": "Pesan tidak boleh kosong"}), 400

    sesi = ambil_sesi(session_id)
    pesan_lengkap = tambahkan_data_bmkg(pesan)
    darurat = cek_darurat(pesan)

    def alur_jawaban():
        if darurat:
            yield PESAN_DARURAT  # tampil duluan, tanpa menunggu AI
        try:
            yield from stream_reply(sesi, pesan_lengkap)
        except Exception as e:
            print("ERROR saat menjawab:", repr(e))  # muncul di terminal
            SESI.pop(session_id, None)  # reset sesi yang rusak
            yield ("(Maaf, terjadi kesalahan di server. Percakapan direset, "
                   f"silakan kirim ulang pertanyaanmu. [detail: {e}])")

    respons = Response(
        stream_with_context(alur_jawaban()),
        mimetype="text/plain; charset=utf-8",
    )
    # Penanda untuk frontend: tampilkan banner merah jika "1"
    respons.headers["X-Darurat"] = "1" if darurat else "0"
    return respons


@app.route("/api/reset", methods=["POST"])
def reset():
    """Mulai percakapan baru (hapus ingatan chat)."""
    data = request.get_json(silent=True) or {}
    SESI.pop(data.get("session_id"), None)
    return jsonify({"ok": True})


@app.route("/api/gempa")
def api_gempa():
    data = gempa_terbaru()
    if data is None:
        return jsonify({"error": "Data BMKG sedang tidak tersedia"}), 503
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True, port=5000)