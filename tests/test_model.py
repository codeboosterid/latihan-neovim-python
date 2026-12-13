import pytest

from tugasku.model import Tugas, parse_prioritas


def test_parse_prioritas_valid():
    assert parse_prioritas("tinggi") == "tinggi"


def test_parse_prioritas_abaikan_spasi_dan_huruf_besar():
    # Bab 3: gagal sampai BUG-1 diperbaiki.
    assert parse_prioritas(" Tinggi ") == "tinggi"
    assert parse_prioritas("RENDAH") == "rendah"


def test_parse_prioritas_tidak_dikenal():
    with pytest.raises(ValueError):
        parse_prioritas("darurat")


def test_ringkas():
    tugas = Tugas(id=1, judul="Pasang Neovim", prioritas="tinggi", selesai=True)
    assert tugas.ringkas() == "[x] #1 Pasang Neovim (tinggi)"


def test_ringkas_dengan_tenggat():
    tugas = Tugas(id=3, judul="Latihan macro", tenggat="2027-01-31")
    assert tugas.ringkas() == "[ ] #3 Latihan macro (sedang) tenggat 2027-01-31"
