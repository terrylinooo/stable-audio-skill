# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

![stable-audio-skill](../assets/cover.webp)

Buat efek suara dan musik latar untuk gim di komputer sendiri, cukup dengan meminta bantuan asisten pemrograman. Skill untuk **Claude Code** dan **OpenAI Codex** ini menjalankan model **Stable Audio 3** berbobot terbuka dari Stability AI secara lokal. Skill ini memasang model, menulis prompt, menghasilkan beberapa variasi, dan merapikan berkas hasilnya.

> Skill ini tidak resmi. Stability AI tidak membuat, tidak berafiliasi dengan, dan tidak memberikan dukungan resmi untuk skill ini. Skill ini tidak menyertakan bobot model. Anda mengunduhnya sendiri dan menyetujui lisensi Stability AI.

## Contoh yang dibuat dengan skill ini

Dibuat saat menguji skill ini, apa adanya (nyalakan suara).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · GPU Intel

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · GPU Intel

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · musik pertarungan bos, 30 detik · GPU Intel

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## Uji coba dan sampel audio

Ingin mendengar hasilnya sebelum memasang skill ini? Kedua artikel memuat hasil uji coba dan sampel audio yang bisa langsung diputar di dalam artikel.

- Efek suara — [Uji coba Stable Audio 3 Small SFX](https://terryl.in/id/blog/stable-audio-3-small-sfx)
- Musik, vokal, lirik, dan percepatan dengan GPU Intel — [Uji coba pembuatan musik dengan Stable Audio 3](https://terryl.in/id/blog/stable-audio-3-music)

## Yang bisa dilakukan

- Membuat efek suara dengan Small SFX dan musik dengan Small. Gunakan Medium untuk musik yang lebih panjang dan lebih kaya.
- Deskripsikan suara dalam bahasa apa pun. Asisten akan menulis prompt dalam bahasa Inggris dan menampilkannya kepada Anda.
- Secara default, setiap permintaan menghasilkan 3 variasi. Seed setiap variasi dicatat agar Anda bisa membuat ulang hasil yang sama.
- Bagian hening pada efek suara dipangkas, lalu efek fade-out singkat ditambahkan di akhir. Tingkat kenyaringan musik disetel ke -16 LUFS. Hasilnya disimpan sebagai WAV dan MP3 (OGG jika diminta). Keluaran asli model juga tetap disimpan.
- Setiap folder keluaran berisi berkas `index.html` kecil untuk mendengarkan dan membandingkan semua variasi.
- Sebelum mengubah apa pun, proses pemasangan menunjukkan apa yang akan diunduh, ukuran unduhan, dan lokasi penyimpanannya, lalu meminta persetujuan Anda. Pembuatan audio berjalan tanpa koneksi internet.

## Pemasangan

Di Claude Code
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

Di Codex
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

Atau minta asisten Anda memasangnya langsung
```
Pasang skill ini: https://github.com/terrylinooo/stable-audio-skill
```

Jika hanya ingin memakainya di satu proyek, kloning repositori ke `.claude/skills/stable-audio` (Claude Code) atau `.agents/skills/stable-audio` (Codex) di dalam proyek tersebut. Jika skill belum muncul, mulai ulang asisten.

Anda memerlukan Linux x86-64 atau Mac dengan chip Apple Silicon (di Windows, lewat WSL2), Python 3.9 atau lebih baru, `git`, [`uv`](https://docs.astral.sh/uv/), dan `ffmpeg` untuk ekspor MP3/OGG dan pemrosesan audio setelah dibuat.

## Cara pakai

Pada penggunaan pertama, asisten memeriksa sistem dan menawarkan pemasangan. Pemasangan hanya berjalan setelah Anda menyetujuinya.

Di Claude Code
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx suara pintu geser futuristis saat terbuka
/stable-audio sfx suara langkah sepatu bot berat di lantai logam, 5 versi
/stable-audio music musik yang tenang untuk menu utama, 60 detik
/stable-audio music musik epik untuk pertarungan melawan bos, format ogg untuk Godot
```

Di Codex, ketik `$` sebagai ganti `/`, atau pilih skill lewat `/skills`.
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx suara pintu geser futuristis saat terbuka
$stable-audio music musik yang tenang untuk menu utama, 60 detik
```

### Atau cukup bilang saja

Tidak perlu perintah. Jelaskan suara yang diinginkan dengan kata-kata sendiri, Claude Code maupun Codex akan memilih skill ini sendiri.
```
Buatkan efek suara tembakan pistol laser untuk game saya
Saya butuh musik santai 60 detik untuk menu utama
Kasih 5 versi suara ambil koin, format ogg untuk Godot
```

| Subperintah | Fungsi |
|---|---|
| `doctor` | Memeriksa perangkat keras, penyimpanan, alat, dan komponen yang sudah terpasang tanpa mengubah sistem |
| `setup` | Menampilkan rencana pemasangan, lalu memasang setelah Anda setuju |
| `sfx` | Membuat efek suara (default 3 detik dan 3 variasi) |
| `music` | Membuat musik (default 30 detik dan 3 variasi, dengan Medium jika diminta) |

Hasilnya disimpan di `./stable-audio-output/<time>-<name>/` dalam proyek Anda.

## Perangkat keras

| Backend | Status | Membuat musik 30 detik dengan Small |
|---|---|---|
| CPU (build resmi LiteRT) | Diuji di Linux | Sekitar 20 detik |
| GPU Intel (PyTorch XPU, fp16) | Eksperimental, diuji di satu laptop dengan Intel Core Ultra 5 | Sekitar 2 detik |
| Mac dengan chip Apple Silicon (build resmi MLX) | Eksperimental, belum diuji dengan skill ini | — |
| Windows (WSL2 + CPU) | Belum diuji | — |
| NVIDIA | Belum didukung | — |

Waktu di atas hanya mencakup pembuatan musik dan diukur di satu laptop. Backend GPU Intel membutuhkan unduhan yang lebih besar dan izin akses ke bobot PyTorch di Hugging Face. Lihat [references/hardware.md](../references/hardware.md) (bahasa Inggris) untuk detailnya.

### Mac

Di Mac dengan chip Apple Silicon (M1 atau lebih baru), `setup` memilih backend `mlx`, yang menjalankan build resmi MLX dari Stability AI di GPU Mac. Pasang `git` dan `uv` terlebih dahulu (misalnya dengan `brew install git uv ffmpeg`). Backend `mlx` belum diuji dengan skill ini. Jika gagal, gunakan backend CPU:
```
/stable-audio setup --backend cpu
```
Di Mac dengan prosesor Intel, Anda bisa mencoba backend CPU (belum diuji).

### Windows

Skill ini tidak bisa dijalankan langsung di Windows. Gunakan WSL2 (belum diuji):
1. Jalankan `wsl --install` di PowerShell, lalu mulai ulang komputer. Perintah ini memasang Ubuntu.
2. Di Ubuntu, pasang alat yang diperlukan dan agen Anda (Claude Code atau Codex):
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. Di Ubuntu, pasang skill ini dengan perintah `git clone` untuk Linux di atas. Jalankan agen di Ubuntu juga, lalu gunakan backend CPU.

### Menggunakan GPU Intel di Codex

Sandbox Codex memblokir akses ke GPU, sehingga backend GPU Intel tidak bisa berjalan di dalamnya dengan setelan bawaan. Saat Codex meminta persetujuan, kamu bisa mengizinkan perintah dijalankan di luar sandbox. Untuk memberikan izin permanen, tambahkan aturan Codex yang hanya berlaku untuk skrip ini. Jalankan perintah berikut untuk menampilkan aturannya:
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
Simpan keluarannya ke `~/.codex/rules/stable-audio.rules`, lalu mulai ulang Codex. Pengaturan ini tidak diperlukan di Claude Code.

## Keterbatasan

- Belum bisa menyanyikan lirik yang Anda berikan. Vokal yang dihasilkan terdengar tanpa kata-kata yang bisa dipahami, dan lirik berbahasa Tionghoa tidak berfungsi.
- Model sulit memahami prompt dalam bahasa selain bahasa Inggris. Dokumentasi model menggunakan prompt berbahasa Inggris, jadi asisten akan menuliskannya dalam bahasa Inggris untuk Anda.
- Small tidak bisa membuat musik lebih dari 2 menit. Medium bisa membuat musik hingga 6 menit 20 detik.
- Pengulangan audio belum tentu mulus. Periksa titik sambungnya sebelum dirilis.

## Lisensi

- Skill ini menggunakan lisensi [MIT](../LICENSE).
- Model Stable Audio 3 menggunakan Stability AI Community License. Penggunaan untuk riset dan keperluan nonkomersial gratis. Penggunaan komersial juga gratis jika total pendapatan tahunan Anda dan para afiliasi kurang dari 1 juta USD. Pengguna komersial wajib mendaftar di <https://stability.ai/community-license>. Dalam hubungan antara Anda dan Stability AI, hasil yang Anda buat adalah milik Anda sejauh diizinkan oleh hukum. Lihat ringkasannya di [references/license.md](../references/license.md) (bahasa Inggris). Informasi ini bukan nasihat hukum.

## Artikel lain dari penulis

Artikel tentang alat AI untuk pengembangan gim tersedia dalam 15 bahasa di <https://terryl.in/id/blog>.
