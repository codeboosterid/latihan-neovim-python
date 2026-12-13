import pytest

from tugasku.cli import main


@pytest.fixture(autouse=True)
def db_sementara(tmp_path, monkeypatch):
    """Setiap tes memakai database sendiri agar tidak menyentuh tugasku.db Anda."""
    monkeypatch.setenv("TUGASKU_DB", str(tmp_path / "uji.db"))


def test_tambah_lalu_daftar(capsys):
    assert main(["tambah", "Belajar Neovim", "--prioritas", "tinggi"]) == 0
    assert main(["daftar"]) == 0
    assert "[ ] #1 Belajar Neovim (tinggi)" in capsys.readouterr().out


def test_lihat_id_tidak_ada(capsys):
    assert main(["lihat", "5"]) == 1
    assert "tidak ditemukan" in capsys.readouterr().err


def test_prioritas_salah(capsys):
    assert main(["tambah", "Coba", "-p", "darurat"]) == 1
    assert "tidak dikenal" in capsys.readouterr().err


def test_alur_crud_lengkap(capsys):
    assert main(["tambah", "Belajar Neovim"]) == 0
    assert main(["ubah", "1", "--judul", "Kuasai Neovim"]) == 0
    assert main(["selesai", "1"]) == 0
    assert main(["lihat", "1"]) == 0
    assert "[x] #1 Kuasai Neovim" in capsys.readouterr().out
    assert main(["hapus", "1"]) == 0
    main(["daftar"])
    assert "Belum ada tugas." in capsys.readouterr().out
