"""Model data untuk satu tugas (lapisan paling dasar dari CRUD)."""

from __future__ import annotations

from dataclasses import dataclass

# Urutan prioritas dari yang paling rendah ke paling tinggi.
PRIORITAS = ("rendah", "sedang", "tinggi")

# Bobot dipakai saat mengurutkan tugas berdasarkan prioritas.
BOBOT_PRIORITAS = {
    "rendah": 1,
    "sedang": 2,
    "tinggi": 3,
}


@dataclass
class Tugas:
    """Satu catatan tugas."""

    id: int
    judul: str
    prioritas: str = "sedang"
    selesai: bool = False
    tenggat: str | None = None  # format YYYY-MM-DD, boleh kosong

    @classmethod
    def dari_baris(cls, baris) -> Tugas:
        """Membuat objek Tugas dari satu baris hasil query SQLite."""
        return cls(
            id=baris["id"],
            judul=baris["judul"],
            prioritas=baris["prioritas"],
            selesai=bool(baris["selesai"]),
            tenggat=baris["tenggat"],
        )

    def ringkas(self) -> str:
        """Mengembalikan satu baris teks untuk ditampilkan di terminal."""
        tanda = "x" if self.selesai else " "
        teks = f"[{tanda}] #{self.id} {self.judul} ({self.prioritas})"
        if self.tenggat:
            teks += f" tenggat {self.tenggat}"
        return teks


def parse_prioritas(teks: str) -> str:
    """Mengubah teks masukan pengguna menjadi nama prioritas yang valid.

    Contoh: "Tinggi", " tinggi " dan "TINGGI" semuanya menjadi "tinggi".
    """
    # BUG-1 (Bab 3): spasi dan huruf besar belum ditangani.
    nilai = teks
    if nilai not in PRIORITAS:
        pilihan = ", ".join(PRIORITAS)
        raise ValueError(f"Prioritas '{teks}' tidak dikenal. Pilih: {pilihan}.")
    return nilai
