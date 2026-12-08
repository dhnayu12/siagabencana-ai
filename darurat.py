# Kata-kata yang menandakan kemungkinan bahaya nyata
KATA_DARURAT = [
    "tolong", "darurat", "terjebak", "tertimbun", "tertimpa", "terluka",
    "berdarah", "pingsan", "sesak napas", "tenggelam", "hanyut",
    "air masuk", "air naik", "kebakaran", "api membesar",
    "tidak bisa keluar", "gak bisa keluar", "ga bisa keluar",
]

# Kata yang menandakan ini hanya latihan
KATA_LATIHAN = ["simulasi", "latihan"]

PESAN_DARURAT = (
    "PERHATIAN: Jika ini keadaan darurat nyata, segera hubungi 112 "
    "(layanan darurat nasional, gratis).\n\n"
)


def cek_darurat(pesan):
    """True jika pesan kemungkinan berisi keadaan darurat nyata."""
    teks = pesan.lower()
    if any(k in teks for k in KATA_LATIHAN):
        return False
    return any(k in teks for k in KATA_DARURAT)


# Uji langsung di terminal
if __name__ == "__main__":
    contoh = [
        "Tolong, saya terjebak, air terus naik",
        "Apa isi tas siaga bencana?",
        "Saya mau simulasi kebakaran",
    ]
    for c in contoh:
        print(cek_darurat(c), "-", c)