"""Tes CRUD. Empat tes sengaja gagal sampai bug latihannya diperbaiki."""

import pytest

# ------------------------------------------------------------------ Create


def test_tambah_memberi_id_berurutan(repo):
    assert repo.tambah("Satu").id == 1
    assert repo.tambah("Dua").id == 2


def test_tambah_judul_kosong_ditolak(repo):
    with pytest.raises(ValueError):
        repo.tambah("   ")


def test_tambah_prioritas_huruf_besar(repo):
    # Bab 3: gagal sampai BUG-1 diperbaiki.
    assert repo.tambah("Coba", prioritas="Tinggi").prioritas == "tinggi"


def test_isi_contoh(repo):
    assert repo.isi_contoh() == 6
    assert len(repo.semua()) == 6


# -------------------------------------------------------------------- Read


def test_ambil(repo_isi):
    assert repo_isi.ambil(2).judul == "Coba LazyVim"


def test_ambil_id_tidak_ada(repo):
    with pytest.raises(KeyError):
        repo.ambil(99)


def test_semua_urut_prioritas(repo_isi):
    assert [t.prioritas for t in repo_isi.semua()] == ["tinggi", "sedang", "rendah"]


def test_semua_filter_selesai(repo_isi):
    # Bab 4: gagal sampai BUG-2 diperbaiki.
    assert [t.id for t in repo_isi.semua(selesai=True)] == [1]
    assert [t.id for t in repo_isi.semua(selesai=False)] == [2, 3]


def test_cari_tanpa_peduli_huruf_besar(repo_isi):
    assert [t.id for t in repo_isi.cari("lazyvim")] == [2]
    assert repo_isi.cari("tidak ada") == []


# ------------------------------------------------------------------ Update


def test_ubah_sebagian_kolom(repo_isi):
    tugas = repo_isi.ubah(2, judul="Kuasai LazyVim", prioritas="tinggi")
    assert tugas.judul == "Kuasai LazyVim"
    assert tugas.prioritas == "tinggi"
    assert tugas.tenggat is None  # kolom yang tidak diisi tetap


def test_ubah_tandai_selesai(repo_isi):
    assert repo_isi.ubah(3, selesai=True).selesai is True
    assert repo_isi.ambil(3).tenggat == "2027-01-31"


def test_ubah_id_tidak_ada(repo):
    with pytest.raises(KeyError):
        repo.ubah(99, judul="X")


# ------------------------------------------------------------------ Delete


def test_hapus(repo_isi):
    assert repo_isi.hapus(2).judul == "Coba LazyVim"
    assert [t.id for t in repo_isi.semua()] == [1, 3]


def test_hapus_id_tidak_ada(repo):
    with pytest.raises(KeyError):
        repo.hapus(99)


# --------------------------------------------------------------- Statistik


def test_statistik(repo_isi):
    # Bab 9: gagal sampai BUG-4 diperbaiki.
    assert repo_isi.statistik() == (3, 1, 33.3)


def test_statistik_database_kosong(repo):
    # Bab 10: gagal sampai BUG-3 diperbaiki.
    assert repo.statistik() == (0, 0, 0.0)
