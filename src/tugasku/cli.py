"""Antarmuka baris perintah (CLI) untuk Tugasku."""

from __future__ import annotations

import sys
import os
import argparse
from pathlib import Path

from tugasku.model import PRIORITAS
from tugasku.repo import RepositoriTugas

DB_BAWAAN = "tugasku.db"


def lokasi_db() -> Path:
    """Lokasi berkas database. Bisa diganti lewat variabel lingkungan TUGASKU_DB."""
    return Path(os.environ.get("TUGASKU_DB", DB_BAWAAN))


def buat_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tugasku",
        description="Catatan tugas sederhana (CRUD) untuk latihan Neovim.",
    )
    sub = parser.add_subparsers(dest="perintah", required=True)
    bantuan_prioritas = f"salah satu dari {', '.join(PRIORITAS)}"

    # Create
    p = sub.add_parser("tambah", help="tambah tugas baru")
    p.add_argument("judul", help="judul tugas, gunakan tanda kutip")
    p.add_argument("-p", "--prioritas", default="sedang", help=bantuan_prioritas)
    p.add_argument("-t", "--tenggat", help="tenggat dengan format YYYY-MM-DD")
    sub.add_parser("isi-contoh", help="isi database dengan 6 tugas contoh")

    # Read
    p = sub.add_parser("daftar", help="tampilkan semua tugas")
    p.add_argument("--selesai", action="store_true", help="hanya yang sudah selesai")
    p.add_argument("--belum", action="store_true", help="hanya yang belum selesai")
    p = sub.add_parser("lihat", help="tampilkan satu tugas")
    p.add_argument("id", type=int)
    p = sub.add_parser("cari", help="cari tugas berdasarkan judul")
    p.add_argument("kata_kunci")
    sub.add_parser("statistik", help="tampilkan persentase tugas selesai")

    # Update
    p = sub.add_parser("ubah", help="ubah judul, prioritas, atau tenggat")
    p.add_argument("id", type=int)
    p.add_argument("--judul")
    p.add_argument("-p", "--prioritas", help=bantuan_prioritas)
    p.add_argument("-t", "--tenggat")
    p = sub.add_parser("selesai", help="tandai tugas selesai")
    p.add_argument("id", type=int)

    # Delete
    # TODO(latihan): penanda untuk latihan Bab 5, tidak perlu dikerjakan.
    p = sub.add_parser("hapus", help="hapus tugas")
    p.add_argument("id", type=int)

    return parser


def jalankan(args: argparse.Namespace, repo: RepositoriTugas) -> None:
    if args.perintah == "tambah":
        tugas = repo.tambah(args.judul, args.prioritas, args.tenggat)
        print(f"Ditambahkan: {tugas.ringkas()}")

    elif args.perintah == "isi-contoh":
        print(f"{repo.isi_contoh()} tugas contoh ditambahkan.")

    elif args.perintah == "daftar":
        filter_selesai = True if args.selesai else False if args.belum else None
        daftar = repo.semua(selesai=filter_selesai)
        if not daftar:
            print("Belum ada tugas.")
        for tugas in daftar:
            print(tugas.ringkas())

    elif args.perintah == "lihat":
        print(repo.ambil(args.id).ringkas())

    elif args.perintah == "cari":
        for tugas in repo.cari(args.kata_kunci):
            print(tugas.ringkas())

    elif args.perintah == "statistik":
        total, jumlah_selesai, persen = repo.statistik()
        print(f"{total} tugas, {jumlah_selesai} selesai ({persen}%).")

    elif args.perintah == "ubah":
        tugas = repo.ubah(args.id, judul=args.judul, prioritas=args.prioritas, tenggat=args.tenggat)
        print(f"Diubah: {tugas.ringkas()}")

    elif args.perintah == "selesai":
        tugas = repo.ubah(args.id, selesai=True)
        print(f"Selesai: {tugas.ringkas()}")

    elif args.perintah == "hapus":
        tugas = repo.hapus(args.id)
        print(f"Dihapus: {tugas.ringkas()}")


def main(argv: list[str] | None = None) -> int:
    args = buat_parser().parse_args(argv)
    repo = RepositoriTugas(lokasi_db())
    try:
        jalankan(args, repo)
    except (ValueError, KeyError) as galat:
        pesan = galat.args[0] if galat.args else galat
        print(f"Galat: {pesan}", file=sys.stderr)
        return 1
    finally:
        repo.tutup()
    return 0
