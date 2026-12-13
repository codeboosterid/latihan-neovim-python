import pytest

from tugasku.repo import RepositoriTugas


@pytest.fixture
def repo():
    """Database SQLite di memori, kosong untuk setiap tes."""
    r = RepositoriTugas(":memory:")
    yield r
    r.tutup()


@pytest.fixture
def repo_isi(repo):
    """Tiga tugas contoh: #1 selesai, #2 dan #3 belum."""
    repo.tambah("Pasang Neovim", prioritas="tinggi")
    repo.tambah("Coba LazyVim", prioritas="sedang")
    repo.tambah("Belajar text object", prioritas="rendah", tenggat="2027-01-31")
    repo.koneksi.execute("UPDATE tugas SET selesai = 1 WHERE id = 1")
    return repo
