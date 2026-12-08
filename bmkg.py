import time
import requests

URL_GEMPA = "https://data.bmkg.go.id/DataMKG/TEWS/autogempa.json"

# Cache: simpan hasil 5 menit supaya tidak terlalu sering memanggil BMKG
_cache = {"waktu": 0, "data": None}


def gempa_terbaru():
    """Ambil data gempa terbaru dari BMKG. Mengembalikan dict, atau None jika gagal."""
    if _cache["data"] and time.time() - _cache["waktu"] < 300:
        return _cache["data"]

    try:
        respons = requests.get(URL_GEMPA, timeout=10)
        respons.raise_for_status()
        g = respons.json()["Infogempa"]["gempa"]
    except Exception as e:
        print("Gagal mengambil data BMKG:", e)
        return None

    data = {
        "tanggal": g.get("Tanggal"),
        "jam": g.get("Jam"),
        "magnitudo": g.get("Magnitude"),
        "kedalaman": g.get("Kedalaman"),
        "wilayah": g.get("Wilayah"),
        "potensi": g.get("Potensi"),
        "dirasakan": g.get("Dirasakan"),
        "sumber": "BMKG (data.bmkg.go.id)",
    }
    _cache["data"] = data
    _cache["waktu"] = time.time()
    return data


def gempa_sebagai_teks(data):
    """Ubah data gempa menjadi teks untuk disisipkan ke pesan AI."""
    return (
        f"Tanggal: {data['tanggal']}, Jam: {data['jam']}\n"
        f"Magnitudo: {data['magnitudo']}, Kedalaman: {data['kedalaman']}\n"
        f"Wilayah: {data['wilayah']}\n"
        f"Potensi: {data['potensi']}\n"
        f"Dirasakan: {data['dirasakan']}"
    )


# Uji langsung di terminal
if __name__ == "__main__":
    print(gempa_terbaru())