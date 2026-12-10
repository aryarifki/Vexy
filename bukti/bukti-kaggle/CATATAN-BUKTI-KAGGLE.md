# Catatan Bukti Kaggle Fase 2 — Render Paralel Harness Vexy

Tanggal: 2026-12-10 (WIB). Gaya uji: `gaya-02-panjang` (DURATION 62,4 dtk,
1280×720, 30 fps). Rencana chunk sama dengan acuan lokal babak pertama:
[0, 20,8), [20,8, 41,6), [41,6, 62,4) — masing-masing 624 frame.

## Putusan: HASIL NEGATIF (sah) — Kaggle tidak mengeksekusi apa pun hari ini

Bukan kegagalan harness dan bukan kegagalan Playwright/Chromium di kernel:
**tidak ada satu pun kernel yang pernah keluar dari status QUEUED selama
±75 menit pemantauan**, dan **pembuatan dataset Kaggle tidak pernah
terwujud** meski unggahan dilaporkan berhasil tiga kali. Tahap yang gagal
adalah tahap penyediaan layanan Kaggle (antrean eksekusi batch + pemrosesan
dataset), sebelum kode Vexy apa pun sempat berjalan. Kredensial Kaggle:
terkonfigurasi di mesin ini (berkas kredensial ada; isinya tidak pernah
dibaca/ditampilkan). Kaggle CLI 2.2.5 di `~/workspace/kaggle-venv/bin/kaggle`
(pola yang sama dengan jalur Wealthnest terbukti).

## Kronologi pendekatan (semua dicoba, sesuai urutan)

Epoch acuan: T0 push pertama = 1796874958 (±10:56 WIB).

### 1. Pola Wealthnest persis: dataset privat + 3 kernel (GAGAL di dataset)

- Paket `pkg-dataset/project.tar.gz` (6,9 MB): `render.py` + `vendor/`
  utuh + `gaya-02-panjang/`, metadata meniru `ds-v2` Wealthnest.
- `kaggle datasets create` melaporkan "Upload successful" dan "Your
  private Dataset is being created", tetapi dataset **tidak pernah muncul**
  di `kaggle datasets list --mine`, dan `kaggle datasets status
  aryarifky/vexy-render-bukti` menjawab persis:

  ```
  403 Client Error: Forbidden for url: https://api.kaggle.com/v1/datasets.DatasetApiService/GetDatasetStatus
  You don't have access to this resource.
  ```

  (403 adalah jawaban Kaggle untuk sumber daya privat yang tidak ada.)
- 3 kernel `vexy-render-parallel-1..3` ter-push (versi 1) tetapi CLI
  memperingatkan: `The following are not valid dataset sources and could
  not be added to the kernel: ['aryarifky/vexy-render-bukti']` — jadi
  kernel berjalan tanpa sumber data. Ketiganya berstatus QUEUED terus
  sampai dihapus (±35 menit) untuk membebaskan slot sesi.
- Percobaan dataset kedua dengan slug/metadata berbeda
  (`aryarifky/vexy-bukti-2`, metadata minimal) memberi hasil identik:
  unggahan "successful", status tetap 403, tidak muncul di daftar.

### 2. Semat base64 penuh di notebook (GAGAL di batas ukuran kernel)

- Notebook berisi `project.tar.gz` utuh sebagai base64 (9,52 MB):
  push ditolak persis dengan
  `400 Client Error: Bad Request for url: https://api.kaggle.com/v1/kernels.KernelsApiService/SaveKernel`.
- Varian ramping (hanya 1 entri `fonts-map.json` yang dipakai gaya ini +
  22 berkas woff2 yang dirujuknya; tar 1,1 MB, notebook 1,74 MB dengan
  pembungkusan baris 100 karakter): tetap 400 yang sama.
- Kontrol: notebook mini ter-push normal; notebook uji 0,63 MB ter-push
  normal. Jadi ada batas ukuran notebook Kaggle di antara ±0,6 MB dan
  ±1,7 MB yang menolak kedua varian semat langsung.

### 3. Bagi muatan ke 2 kernel pembawa + `kernel_sources` (TER-PUSH, TIDAK PERNAH JALAN)

- Muatan dirampingkan lagi secara sah di sisi pengemasan (render.py dan
  gabung.py TIDAK diubah): `three.min.js` diganti placeholder 1 baris
  karena `source.html` gaya-02-panjang terbukti tidak memuat skrip
  eksternal apa pun (tidak ada `src=` eksternal; kata "three" muncul
  sekali sebagai teks) — berkasnya tetap ada hanya untuk memenuhi
  `read_bytes()` di render.py, isinya tidak pernah diminta halaman gaya
  ini. Hasil: `project-mini.tar.xz` 886 KB, base64 1.208.460 karakter,
  dibagi dua berkas bagian.
- Saat push pembawa pertama kali dicoba, muncul bukti batas sesi persis:

  ```
  Kernel push error: Maximum batch CPU session count of 5 reached.
  ```

  Lima slot sesi CPU batch akun terisi kernel-kernel QUEUED dari
  pendekatan 1–2. Kernel uji dan kernel pendekatan 1 dihapus lewat
  `kaggle kernels delete` (terkonfirmasi "deleted successfully") untuk
  membebaskan slot — bukan karena error lain.
- Sesudah itu 5 kernel berhasil ter-push dan tercatat waktunya di
  `log/push-log.txt`: `vexy-carrier-1`, `vexy-carrier-2` (T0 1796875835),
  lalu `vexy-render-1..3` (T0_RENDER_PUSH 1796876698) yang memakai
  `kernel_sources` kedua pembawa, mengekstrak muatan, memasang Playwright
  + Chromium, dan merender satu chunk per kernel.
- **Kelima kernel berstatus `KernelWorkerStatus.QUEUED` tanpa henti**
  sampai akhir pemantauan (epoch 1796877419, ±50 menit sesudah push
  render, ±75 menit sesudah push pertama hari ini). Log polling mentah:
  `log/status-carriers.log` (48 baris) dan `log/status-renders.log`.
  Skrip polling `log/poll-renders.sh` masih berjalan di latar dan akan
  mencatat bila status berubah; kernel-kernel itu dibiarkan ter-push
  (tidak dihapus) agar putaran berikutnya tinggal memanen hasilnya.

## Perbandingan waktu

- Lokal berurutan babak pertama (acuan): ±3 menit per chunk, ±9 menit
  untuk 3 chunk; gabung lokal terverifikasi 1872 frame / 62,421 dtk.
- Kaggle hari ini: waktu ujung-ke-ujung **tidak terukur karena tidak ada
  eksekusi** — antrean tidak bergerak sama sekali dalam jendela ±75
  menit. Ini berbeda tajam dari jalur Wealthnest 2026-12-09 di akun yang
  sama (antre per kernel hanya ±16–20 detik, 4 kernel berjalan bersamaan,
  ujung-ke-ujung bersih 301 detik), jadi kemacetan ini spesifik hari/
  jendela ini, bukan sifat jalurnya.

## Verifikasi hasil gabung

Tidak dilakukan — tidak ada chunk Kaggle yang dihasilkan untuk diunduh.
Angka acuan lokal tetap: total 1872 frame, 62,421 dtk, MD5 frame 624
`e8aa7391…`, frame 1248 `de559fb3…`, freezedetect bersih
(`~/workspace/vexy/fase2/bukti/CATATAN-BUKTI.md`).

## Friksi yang terbukti (untuk putaran berikut)

1. Pembuatan dataset via CLI bisa melaporkan sukses unggah tetapi tidak
   pernah terwujud (403 di status, absen di daftar) — periksa
   `datasets list --mine` sebelum push kernel yang bergantung padanya.
2. Batas ukuran notebook Kaggle menolak sematan base64 ≥ ±1,7 MB;
   0,63 MB lolos. Muatan > ±0,6 MB harus lewat dataset atau dibagi via
   kernel pembawa + `kernel_sources` (pola pendekatan 3, sudah ter-push).
3. Batas 5 sesi CPU batch bersamaan per akun nyata dan dihitung dari
   kernel QUEUED juga; kernel macet harus dihapus untuk membebaskan slot.
4. Antrean batch bisa diam total ≥ 75 menit (hari ini) vs ±20 detik
   (kemarin, Wealthnest) — jadwalkan bukti paralel dengan bantalan antre
   yang besar, dan pisahkan "kernel ter-push" dari "kernel berjalan".

## Berkas di folder ini

- `kernel/` — semua notebook + metadata yang dipakai/dicoba
  (shard-1..3 pola dataset, embed-1, slim-1..3, carrier-1..2,
  render-1..3, test-mini, test-big, test-500k).
- `pkg-dataset/`, `pkg-dataset2/`, `pkg/`, `pkg-slim/`, `pkg-mini/`,
  `project-slim.tar.gz`, `project-mini.tar.xz` — paket-paket muatan.
- `log/push-log.txt`, `log/status-carriers.log`, `log/status-renders.log`,
  `log/poll-carriers.sh`, `log/poll-renders.sh` — jejak waktu dan status.
- Folder `unduhan/` kosong: tidak ada keluaran kernel untuk diunduh.
