# Latihan Neovim dengan Python: Tugasku

> **Branch `solusi`.** Branch ini berisi kunci jawaban: BUG-1 sampai BUG-4 sudah diperbaiki, sehingga `pytest` menghasilkan 25 passed. Kembali ke latihan dengan `git switch main`.

Proyek latihan pendamping e-book **Panduan Lengkap Shortcut Neovim untuk Programmer** (edisi 2027) karya Faizal Harwin, S.Kom.

Isinya satu proyek CRUD kecil bernama **Tugasku**, yaitu catatan tugas lewat terminal. Kodenya sudah lengkap. Anda tinggal membukanya di Neovim dan mengerjakan latihan shortcut dari Bab 1 sampai Bab 13: navigasi, edit, text object, cari-ganti, window dan buffer, LSP, debug, dan test. Di sepanjang latihan, Anda juga memperbaiki 4 bug kecil yang masing-masing cukup diubah satu baris.

> **Disclaimer.** Ini panduan dan proyek latihan independen. Proyek ini tidak berafiliasi dengan, dan tidak didukung oleh, proyek Neovim maupun LazyVim. Nama Neovim dan LazyVim dipakai hanya untuk menyebut perangkat lunak yang dibahas.

## Isi repositori

```text
latihan-neovim-python/
├── src/tugasku/
│   ├── model.py        data Tugas dan validasi prioritas
│   ├── repo.py         operasi CRUD ke SQLite (tambah, ambil, semua, cari, ubah, hapus)
│   └── cli.py          perintah terminal
├── tests/              tes pytest (5 tes sengaja gagal sampai 4 bug diperbaiki)
├── latihan/            berkas kecil yang dipakai di latihan buku (latihan2.js, latihan4.py, dst.)
├── .vscode/launch.json konfigurasi debug, dibaca otomatis oleh nvim-dap
├── pyproject.toml      konfigurasi paket, pytest, ruff, dan pyright
└── LICENSE             lisensi MIT untuk kode
```

Kode CRUD sudah lengkap. Anda **tidak perlu menulis logika program**. Tugas Anda hanya berlatih shortcut di atas kode ini dan memperbaiki 4 bug yang masing-masing cukup diubah satu baris. Hanya modul bawaan Python yang dipakai (termasuk `sqlite3`), tanpa framework.

Kunci jawaban ada di branch `solusi`.

## Yang dibutuhkan

- Neovim 0.12 atau lebih baru (disarankan versi terbaru), dengan LazyVim terpasang (lihat bagian Persiapan A di buku).
- Python 3.10 atau lebih baru.
- Git.
- Di LazyVim, aktifkan extra berikut lewat `:LazyExtras` (arahkan kursor ke nama extra, tekan `x`, lalu buka ulang Neovim):
  - `lang.python` (server bahasa pyright dan ruff, adapter test dan debug Python)
  - `dap.core` (debugger)
  - `test.core` (test runner)

## Persiapan di Windows (PowerShell)

1. Instal Python dan Git bila belum ada.

   ```powershell
   winget install -e --id Python.Python.3.13
   winget install -e --id Git.Git
   ```

   Tutup lalu buka lagi PowerShell, kemudian periksa dengan `py --version` dan `git --version`.

2. Unduh repositori ini dan masuk ke foldernya.

   ```powershell
   git clone https://github.com/codeboosterid/latihan-neovim-python.git
   cd latihan-neovim-python
   ```

3. Buat virtual environment, aktifkan, lalu pasang paket beserta pytest dan debugpy.

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -e ".[dev]"
   ```

   Bila muncul pesan bahwa menjalankan skrip dinonaktifkan, jalankan sekali perintah berikut, lalu ulangi baris `Activate.ps1`:

   ```powershell
   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
   ```

4. Jalankan tes. Hasil yang benar untuk kode awal adalah **5 failed, 20 passed**. Tes yang gagal itu memang disengaja.

   ```powershell
   pytest
   ```

5. Buka proyek di Neovim dari PowerShell yang venv-nya masih aktif.

   ```powershell
   nvim .
   ```

## Persiapan di Linux dan macOS

```bash
git clone https://github.com/codeboosterid/latihan-neovim-python.git
cd latihan-neovim-python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest          # hasil awal: 5 failed, 20 passed (disengaja)
nvim .
```

Di Ubuntu atau Debian, bila `python3 -m venv` gagal, pasang dulu paket `python3-venv` lewat `sudo apt install python3-venv`.

## Memeriksa bahwa semuanya terhubung

Di dalam Neovim, buka `src/tugasku/repo.py`, lalu periksa:

| Periksa | Cara | Hasil yang diharapkan |
| --- | --- | --- |
| Server bahasa aktif | `<leader>cl` | Ada `pyright` (atau `basedpyright`) dan `ruff`. |
| Virtual environment | `<leader>cv` | Pilih `.venv` milik proyek ini bila belum terpilih. |
| Adapter debug | `:Mason` | Paket `debugpy` terpasang. Bila belum, jalankan `:MasonInstall debugpy`. |
| Kesehatan umum | `:checkhealth` | Tidak ada error merah untuk Python. |

Bila diagnostik tidak muncul, keluar dari Neovim, pastikan venv aktif di terminal, lalu jalankan `nvim .` lagi dari folder proyek.

## Mencoba aplikasinya

Tugasku punya operasi CRUD lengkap: **C**reate (`tambah`), **R**ead (`daftar`, `lihat`, `cari`), **U**pdate (`ubah`, `selesai`), dan **D**elete (`hapus`).

```text
python -m tugasku isi-contoh
python -m tugasku tambah "Belajar Neovim" --prioritas tinggi --tenggat 2027-01-31
python -m tugasku daftar
python -m tugasku lihat 7
python -m tugasku cari macro
python -m tugasku ubah 7 --judul "Kuasai Neovim"
python -m tugasku selesai 7
python -m tugasku hapus 5
python -m tugasku statistik
```

Data disimpan di berkas `tugasku.db` pada folder tempat perintah dijalankan. Berkas ini diabaikan Git. Untuk mulai dari kosong, hapus saja berkasnya.

Pada kode awal, sebagian perintah memberi hasil yang salah atau error. Itu memang bagian dari latihan.

## Daftar latihan per bab

Setiap latihan memakai shortcut dari bab yang bersangkutan di buku. Nomornya memakai awalan **P** (proyek) agar tidak tertukar dengan latihan di buku. Bila sebuah shortcut tidak bekerja di instalasi Anda, periksa pemetaan aktif dengan `<leader>sk`.

Saran: setelah setiap bab, simpan pekerjaan Anda dengan commit lewat lazygit (`<leader>gg`) agar mudah melihat perubahan dengan `]h` di bab berikutnya.

### Bab 1. Mode dan perintah dasar

| No | Tugas | Shortcut |
| --- | --- | --- |
| P1.1 | Buka proyek dengan `nvim .`, lalu buka `README.md`. Tambahkan satu baris berisi nama Anda di paling bawah, lalu simpan. | `G`, `o`, `<Esc>`, `:w` atau `<C-s>` |
| P1.2 | Tampilkan semua shortcut yang aktif di buffer ini. | `<leader>?` |
| P1.3 | Buka terminal di dalam Neovim, jalankan `python -m tugasku isi-contoh` lalu `pytest`, kemudian kembali ke mode Normal. | `:terminal`, `<C-\><C-n>` |
| P1.4 | Keluar dari semua window. | `:qa` |

Hasil `pytest` pada P1.3 harus **5 failed, 20 passed**.

### Bab 2. Navigasi dan gerakan kursor

Buka `src/tugasku/repo.py`. Berkas ini berisi seluruh operasi CRUD.

| No | Tugas | Shortcut |
| --- | --- | --- |
| P2.1 | Lompat ke baris terakhir, lalu kembali ke baris pertama. | `G`, `gg` |
| P2.2 | Telusuri fungsi satu per satu memakai gerakan paragraf. Temukan bagian Create, Read, Update, dan Delete. | `}`, `{` |
| P2.3 | Pasang mark `a` di `def ubah`, lompat ke `def tambah`, lalu kembali ke mark. | `ma`, `` `a `` |
| P2.4 | Lompat ke kata `statistik` memakai Flash, lalu kembali ke posisi sebelumnya. | `s`, `<C-o>` |
| P2.5 | Buka `src/tugasku/model.py`. Taruh kursor di `{` pada `BOBOT_PRIORITAS`, lalu lompat ke pasangan `}`. | `%` |
| P2.6 | Di baris `raise ValueError(` pada `parse_prioritas`, lompat ke tanda `(`, lalu ke tanda `.` berikutnya. | `f(`, `f.`, `;` |

### Bab 3. Mengedit teks (perbaiki BUG-1)

Di `model.py`, cari komentar `BUG-1`. Fungsi `parse_prioritas` menolak masukan seperti `" Tinggi "`, sehingga `python -m tugasku tambah "Coba" -p Tinggi` gagal.

| No | Tugas | Shortcut |
| --- | --- | --- |
| P3.1 | Pindah ke baris `nilai = teks` di bawah komentar BUG-1, lalu tambahkan `.strip().lower()` di akhir baris. | `j`, `A`, `<Esc>` |
| P3.2 | Hapus baris komentar BUG-1. Batalkan, lalu ulangi. | `k`, `dd`, `u`, `<C-r>` |
| P3.3 | Pindahkan baris `"sedang": 2,` di `BOBOT_PRIORITAS` ke atas satu baris, lalu kembalikan. | `<A-k>`, `<A-j>` |
| P3.4 | Beri komentar pada baris `"tinggi": 3,`, lalu hapus lagi komentarnya. | `gcc` |
| P3.5 | Simpan, lalu format berkas. | `<C-s>`, `<leader>cf` |

Hasil `pytest` setelah Bab 3: **3 failed, 22 passed**.

### Bab 4. Text object, Visual, register, dan macro (perbaiki BUG-2)

Buka `repo.py`, lalu cari komentar `BUG-2`. Perintah `daftar --selesai` justru menampilkan tugas yang belum selesai.

| No | Tugas | Shortcut |
| --- | --- | --- |
| P4.1 | Di baris `(int(not selesai),)`, taruh kursor di dalam kurung `int(...)`, lalu ganti isinya menjadi `selesai`. | `ci(` |
| P4.2 | Hapus komentar BUG-2. | `dd` |
| P4.3 | Pilih seluruh fungsi `ambil`, lalu salin. Pilih ulang seleksi tadi, lalu batalkan seleksinya. | `vaf`, `y`, `gv`, `<Esc>` |
| P4.4 | Di `cli.py`, ganti isi teks `description="..."` dengan kalimat Anda sendiri tanpa menghapus tanda kutip. | `ci"` |
| P4.5 | Salin satu baris ke register `b`, pindah ke tempat lain, lalu tempel isi register `b`. Batalkan setelahnya. | `"byy`, `"bp`, `u` |
| P4.6 | Buka `latihan/bab04-judul.txt`. Rekam macro yang mengubah satu baris menjadi `python -m tugasku tambah "Belajar mode Visual"`, lalu putar untuk lima baris sisanya. | `qa`, `I`, `A`, `<Esc>`, `j`, `q`, `5@a` |
| P4.7 | Kerjakan latihan 4.1 sampai 4.8 di buku memakai `latihan/latihan4.py`. | Lihat Bab 4 |

Hasil `pytest` setelah Bab 4: **2 failed, 23 passed**.

### Bab 5. Pencarian dan penggantian

| No | Tugas | Shortcut |
| --- | --- | --- |
| P5.1 | Tampilkan semua komentar `TODO` di proyek. Ada dua penanda latihan. | `<leader>st` |
| P5.2 | Cari teks `BUG-` di seluruh proyek untuk melihat bug yang tersisa. | `<leader>sg` |
| P5.3 | Di `repo.py`, taruh kursor di `koneksi`, lalu lompat ke kemunculan berikutnya dan sebelumnya. | `*`, `n`, `N` |
| P5.4 | Di `repo.py`, ganti semua `kursor` menjadi `cur` dengan konfirmasi di setiap tempat, lalu batalkan semuanya. | `:%s/kursor/cur/gc`, `u` |
| P5.5 | Buka alat cari dan ganti seluruh proyek, cari `Tugasku`, tetapi jangan terapkan penggantiannya. | `<leader>sr` |
| P5.6 | Buka lagi hasil picker terakhir. | `<leader>sR` |

### Bab 6. Window, buffer, dan tab

| No | Tugas | Shortcut |
| --- | --- | --- |
| P6.1 | Buka `src/tugasku/repo.py`, belah window ke kanan, lalu buka `tests/test_repo.py` di window kanan. | `<leader>` lalu `\|`, `<leader><space>` |
| P6.2 | Berpindah bolak-balik antara kode dan tesnya. | `<C-h>`, `<C-l>` |
| P6.3 | Perbesar window tes sementara, lalu kembalikan. | `<leader>wm` |
| P6.4 | Buka juga `model.py` dan `cli.py`, lalu pindah ke buffer sebelumnya dan berikutnya. | `<S-h>`, `<S-l>` |
| P6.5 | Pilih buffer `cli.py` dari daftar picker. | `<leader>,` |
| P6.6 | Tutup semua buffer kecuali yang sedang dibuka. | `<leader>bo` |
| P6.7 | Buat tab baru untuk membaca `README.md`, lalu tutup tab itu. | `<leader><tab><tab>`, `<leader><tab>d` |

### Bab 7. Ruang kerja: proyek, explorer, dan tampilan

Latihannya ada di buku (11 langkah) dan memakai proyek ini.

### Bab 8. Shortcut LazyVim

| No | Tugas | Shortcut |
| --- | --- | --- |
| P8.1 | Cari berkas `model.py` tanpa explorer. | `<leader><space>` |
| P8.2 | Buka explorer, lihat isi folder `tests/`, lalu tutup explorer. | `<leader>e` |
| P8.3 | Ubah satu kata di `cli.py`, lalu lompat ke hunk perubahan dan lihat pratinjaunya. | `]h`, `<leader>ghp` |
| P8.4 | Kembalikan hunk itu ke versi Git. | `<leader>ghr` |
| P8.5 | Buka terminal melayang, jalankan `python -m tugasku daftar`, lalu tutup dengan shortcut yang sama. | `<c-/>` |
| P8.6 | Buka lazygit, lalu commit perbaikan Bab 3 dan Bab 4 (perlu lazygit terpasang). | `<leader>gg` |

### Bab 9. LSP dan coding sehari-hari (perbaiki BUG-4)

Buka `src/tugasku/repo.py`.

| No | Tugas | Shortcut |
| --- | --- | --- |
| P9.1 | Periksa server bahasa yang aktif. | `<leader>cl` |
| P9.2 | Lompat ke error berikutnya, lalu tampilkan pesannya. Server bahasa menandai nama variabel yang salah ketik di fungsi `statistik`. Perbaiki namanya, lalu hapus komentar BUG-4. | `]e`, `<leader>cd`, `ciw` |
| P9.3 | Hapus `import os` yang tidak terpakai di `repo.py` memakai code action. | `<leader>ca` |
| P9.4 | Buka `cli.py`, lalu rapikan urutan baris `import` di bagian atas. | `<leader>co` |
| P9.5 | Di `cli.py`, pergi ke definisi `repo.tambah`, lalu kembali. | `gd`, `<C-o>` |
| P9.6 | Tampilkan semua tempat `parse_prioritas` dipakai. | `gr` |
| P9.7 | Baca dokumentasi `Tugas.ringkas` tanpa membuka berkasnya. | `K` |
| P9.8 | Ganti nama parameter `kata_kunci` di fungsi `cari` menjadi `kunci`. | `<leader>cr` |
| P9.9 | Buka daftar diagnostik seluruh proyek. Untuk folder `src`, daftarnya harus kosong. | `<leader>xx` |

Hasil `pytest` setelah Bab 9: **1 failed, 24 passed**.

### Bab 10. Debugging dan testing (perbaiki BUG-3)

Tes yang masih gagal adalah `test_statistik_database_kosong`. Statistik pada database kosong membuat program berhenti dengan error.

| No | Tugas | Shortcut |
| --- | --- | --- |
| P10.1 | Jalankan semua berkas tes, lalu buka panel ringkasan. | `<leader>tT`, `<leader>ts` |
| P10.2 | Buka `tests/test_repo.py`, taruh kursor di `test_statistik_database_kosong`, jalankan tes terdekat, lalu baca output-nya. | `<leader>tr`, `<leader>to` |
| P10.3 | Di `repo.py`, pasang breakpoint pada baris `persen = jumlah_selesai / total * 100`. | `<leader>db` |
| P10.4 | Ubah breakpoint itu agar hanya berhenti bila `total == 0`. | `<leader>dB` |
| P10.5 | Kembali ke tes tadi, lalu debug tes terdekat sampai berhenti di breakpoint. | `<leader>td` |
| P10.6 | Saat berhenti, pilih teks `total` dengan `v` lalu periksa nilainya. Lewati satu baris, lalu hentikan sesi. | `<leader>de`, `<leader>dO`, `<leader>dt` |
| P10.7 | Perbaiki BUG-3: tepat di atas baris `persen = ...`, tambahkan `if total == 0:` dan `return 0, 0, 0.0`. Lalu ulangi tes terakhir. | `O`, `<leader>tl` |
| P10.8 | Jalankan program lewat debugger memakai konfigurasi `Tugasku: statistik` dari `.vscode/launch.json`. | `<leader>dc` |
| P10.9 | Aktifkan mode watch, lalu simpan `repo.py` dan lihat tes berjalan sendiri. | `<leader>tw` |

Hasil `pytest` setelah Bab 10: **25 passed**. Kerjakan juga latihan 10.1 sampai 10.8 di buku memakai `latihan/test_bagi.py`.

### Bab 13. Putaran penuh

Ulangi satu alur kerja lengkap tanpa mouse, di atas kode yang sudah Anda perbaiki.

1. Buka proyek dengan `nvim .` dan cari `cli.py` dengan `<leader><space>`.
2. Cari fungsi `jalankan` dengan `<leader>ss`, lalu pergi ke `repo.hapus` dengan `gd`.
3. Belah window dengan `<leader>` lalu `|`, buka `tests/test_repo.py`, dan jalankan `test_hapus` dengan `<leader>tr`.
4. Kembali dengan `<C-o>`, format dengan `<leader>cf`, dan pastikan `<leader>xx` bersih.
5. Commit lewat `<leader>gg`.

Ukur waktunya. Ulangi setiap akhir minggu selama rencana 30 hari di Bab 13 buku, lalu bandingkan.

## Kunci jawaban

Bandingkan pekerjaan Anda dengan kunci jawaban:

```bash
git fetch origin
git diff origin/solusi -- src
```

Atau pindah ke branch kunci jawaban dengan `git switch solusi`, lalu kembali dengan `git switch main`.

## Mengulang dari awal

```bash
git restore .
```

Perintah ini membuang semua perubahan Anda pada berkas yang dilacak Git, jadi simpan dulu pekerjaan yang ingin dipertahankan.

## Catatan verifikasi

- Kode dan tes diuji dengan Python 3.13 dan pytest 9 di Linux. Angka hasil `pytest` di setiap bab sudah dicek dengan menerapkan perbaikan bab demi bab.
- Shortcut diambil dari tabel di buku, yang bersumber dari dokumentasi Neovim dan kode sumber LazyVim. Shortcut `<leader>cv` (pilih venv) berasal dari extra `lang.python` di [kode sumber LazyVim](https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/plugins/extras/lang/python.lua).
- Pembacaan otomatis `.vscode/launch.json` oleh nvim-dap tercantum di [dokumentasi nvim-dap](https://github.com/mfussenegger/nvim-dap/blob/master/doc/dap.txt) (bagian `dap-launch.json`).
- **Belum diverifikasi di Windows:** langkah instalasi lewat winget, aktivasi venv di PowerShell, deteksi `.venv` oleh test runner dan debugger, serta pemasangan `debugpy` lewat Mason. Laporkan lewat Issues bila ada langkah yang berbeda.

## Lisensi

Kode di repositori ini memakai [lisensi MIT](LICENSE). Isi e-book tidak termasuk dalam lisensi ini.
