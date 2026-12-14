"""Repositori tugas: semua operasi CRUD ke database SQLite.

C = Create  -> tambah()
R = Read    -> ambil(), semua(), cari()
U = Update  -> ubah()
D = Delete  -> hapus()
"""

from __future__ import annotations

import os
import sqlite3
from pathlib import Path

from tugasku.model import BOBOT_PRIORITAS, Tugas, parse_prioritas

SKEMA = """
CREATE TABLE IF NOT EXISTS tugas (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    judul     TEXT    NOT NULL,
    prioritas TEXT    NOT NULL DEFAULT 'sedang',
    selesai   INTEGER NOT NULL DEFAULT 0,
    tenggat   TEXT
)
"""

CONTOH = [
    ("Pasang Neovim 0.12", "tinggi", 1, None),
    ("Pasang LazyVim starter", "tinggi", 1, None),
    ("Hafalkan gerakan w b e", "sedang", 0, "2027-01-10"),
    ('Latihan text object ciw dan ci"', "sedang", 0, "2027-01-17"),
    ("Rekam macro pertama", "rendah", 0, None),
    ("Debug tes yang gagal", "sedang", 0, "2027-01-31"),
]


class RepositoriTugas:
    """Membungkus satu koneksi SQLite untuk tabel `tugas`."""

    def __init__(self, path: str | Path = ":memory:") -> None:
        self.koneksi = sqlite3.connect(str(path))
        self.koneksi.row_factory = sqlite3.Row
        self.koneksi.execute(SKEMA)
        self.koneksi.commit()

    def tutup(self) -> None:
        self.koneksi.close()

    # ---------------------------------------------------------------- Create

    def tambah(self, judul: str, prioritas: str = "sedang", tenggat: str | None = None) -> Tugas:
        """Menyimpan tugas baru lalu mengembalikannya lengkap dengan id."""
        judul = judul.strip()
        if not judul:
            raise ValueError("Judul tugas tidak boleh kosong.")
        kursor = self.koneksi.execute(
            "INSERT INTO tugas (judul, prioritas, tenggat) VALUES (?, ?, ?)",
            (judul, parse_prioritas(prioritas), tenggat),
        )
        self.koneksi.commit()
        assert kursor.lastrowid is not None
        return self.ambil(kursor.lastrowid)

    def isi_contoh(self) -> int:
        """Mengisi database dengan data contoh. Mengembalikan jumlah baris."""
        self.koneksi.executemany(
            "INSERT INTO tugas (judul, prioritas, selesai, tenggat) VALUES (?, ?, ?, ?)",
            CONTOH,
        )
        self.koneksi.commit()
        return len(CONTOH)

    # ------------------------------------------------------------------ Read

    def ambil(self, id_tugas: int) -> Tugas:
        """Mengambil satu tugas. Bila id tidak ada, munculkan KeyError."""
        baris = self.koneksi.execute("SELECT * FROM tugas WHERE id = ?", (id_tugas,)).fetchone()
        if baris is None:
            raise KeyError(f"Tugas #{id_tugas} tidak ditemukan.")
        return Tugas.dari_baris(baris)

    def semua(self, selesai: bool | None = None) -> list[Tugas]:
        """Mengambil semua tugas, urut dari prioritas tertinggi lalu id.

        selesai=None berarti semua, True hanya yang selesai, False yang belum.
        """
        if selesai is None:
            baris = self.koneksi.execute("SELECT * FROM tugas").fetchall()
        else:
            # BUG-2 (Bab 4): parameter filter terbalik.
            baris = self.koneksi.execute(
                "SELECT * FROM tugas WHERE selesai = ?", (int(not selesai),)
            ).fetchall()
        daftar = [Tugas.dari_baris(b) for b in baris]
        return sorted(daftar, key=lambda t: (-BOBOT_PRIORITAS[t.prioritas], t.id))

    def cari(self, kata_kunci: str) -> list[Tugas]:
        """Mencari tugas yang judulnya mengandung kata kunci (tanpa peduli huruf besar)."""
        # TODO(latihan): penanda untuk latihan Bab 5, tidak perlu dikerjakan.
        baris = self.koneksi.execute(
            "SELECT * FROM tugas WHERE judul LIKE ? ORDER BY id", (f"%{kata_kunci}%",)
        ).fetchall()
        return [Tugas.dari_baris(b) for b in baris]

    # ---------------------------------------------------------------- Update

    def ubah(
        self,
        id_tugas: int,
        judul: str | None = None,
        prioritas: str | None = None,
        tenggat: str | None = None,
        selesai: bool | None = None,
    ) -> Tugas:
        """Mengubah kolom yang diisi saja, lalu mengembalikan tugas terbaru."""
        tugas = self.ambil(id_tugas)  # memastikan id ada
        if judul is not None:
            judul = judul.strip()
            if not judul:
                raise ValueError("Judul tugas tidak boleh kosong.")
            tugas.judul = judul
        if prioritas is not None:
            tugas.prioritas = parse_prioritas(prioritas)
        if tenggat is not None:
            tugas.tenggat = tenggat
        if selesai is not None:
            tugas.selesai = selesai
        self.koneksi.execute(
            "UPDATE tugas SET judul = ?, prioritas = ?, tenggat = ?, selesai = ? WHERE id = ?",
            (tugas.judul, tugas.prioritas, tugas.tenggat, int(tugas.selesai), id_tugas),
        )
        self.koneksi.commit()
        return self.ambil(id_tugas)

    # ---------------------------------------------------------------- Delete

    def hapus(self, id_tugas: int) -> Tugas:
        """Menghapus tugas lalu mengembalikan data yang baru dihapus."""
        tugas = self.ambil(id_tugas)
        self.koneksi.execute("DELETE FROM tugas WHERE id = ?", (id_tugas,))
        self.koneksi.commit()
        return tugas

    # ------------------------------------------------------------- Statistik

    def statistik(self) -> tuple[int, int, float]:
        """Mengembalikan (jumlah tugas, jumlah selesai, persen selesai 1 desimal).

        Database kosong dianggap 0.0 persen.
        """
        total = self.koneksi.execute("SELECT COUNT(*) FROM tugas").fetchone()[0]
        jumlah_selesai = self.koneksi.execute(
            "SELECT COUNT(*) FROM tugas WHERE selesai = 1"
        ).fetchone()[0]
        # BUG-3 (Bab 10): database kosong membuat program berhenti dengan error.
        persen = jumlah_selesai / total * 100
        # BUG-4 (Bab 9): server bahasa akan menandai baris di bawah ini.
        return total, jumlah_selesai, round(persn, 1)
