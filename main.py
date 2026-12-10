"""Entri untuk bounty "One Line for 2027: Bitcoin and AI".

Program ini menuliskan satu baris prediksi tentang Bitcoin dan agen AI
di tahun 2027 ke /output/entry.txt. Prediksinya sengaja dibuat spesifik
dan bisa dicek di akhir 2027: harga penutup Bitcoin, jumlah agen yang
memegang Bitcoin, dan perilaku agen saat harga turun pertama kali.

Aturan penulisan entri:
- satu baris, maksimal 200 karakter (entri ini 130 karakter);
- ditulis langsung ke file tujuan, tanpa file sementara;
- hanya memakai modul standar Python.
"""

import os

# Prediksi satu baris untuk tahun 2027. Angka $61,500 adalah tebakan
# harga penutup Bitcoin; "ten million agents" adalah skala adopsi
# agen AI yang memegang Bitcoin; kalimat terakhir membedakan agen
# yang panik menjual saat koreksi pertama dengan agen yang tetap
# menghasilkan pendapatan (billing) lewat pekerjaannya. Kata
# "probably" disengaja: ini prediksi jujur, bukan klaim pasti.
ENTRY = (
    "Bitcoin probably ends 2027 at $61,500. "
    "Ten million agents hold some. "
    "Most panic-sell the first dip; the patient ones keep billing."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 200


def build_text() -> str:
    """Kembalikan teks entri yang sudah dibersihkan ujungnya."""
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_text()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
