## Struktur backend
- `chatbot.py`: persona, system prompt, koneksi Gemini (model gemini-3.5-flash-lite)
- `bmkg.py`: ambil data gempa terbaru dari BMKG (cache 5 menit)
- `app.py`: server Flask

## API untuk frontend
- `POST /api/chat`: kirim `{"session_id": "...", "message": "..."}`, jawaban berupa teks streaming
- `POST /api/reset`: kirim `{"session_id": "..."}` untuk memulai chat baru
- `GET /api/gempa`: data gempa terbaru (JSON: tanggal, jam, magnitudo, kedalaman,
  wilayah, potensi, dirasakan, sumber). Status 503 jika BMKG tidak bisa diakses.

`session_id` dibuat sekali per pengunjung dengan `crypto.randomUUID()`.
Wajib tampilkan label "Sumber: BMKG" di kartu gempa.