# Mulai dari sini

Paket ini merangkum skrip produksi Kalila dalam satu skill baru. Pengendali produksi.py dan latihan.py ditambahkan untuk memudahkan pemakaian ulang. Foto sumber, rekaman pribadi, model transkripsi dan aplikasi tidak disertakan.

Ekstrak ZIP, buka folder hasil ekstraksi di Codex dan kirim prompt berikut.

> Baca kalila-animasi/SKILL.md. Salin scripts ke folder proyek baru. Cek Blender lalu jalankan mode latihan. Tunjukkan pose awal, seruput, dan akhir dari file Blender.

Untuk proyek sendiri, lampirkan foto dan VO lalu gunakan prompt ini.

> Gunakan kalila-animasi untuk mengubah foto dan VO ini jadi vlog 3D vertikal. Catat ciri tokoh dan bangunan, buat storyboard sesuai suara, lalu render contoh satu adegan dengan latar dan karakter sama-sama bergaya balok. Periksa hasil sebelum merender semua adegan.

## Menjalankan dari salinan scripts

Contoh asli dibuat di macOS dengan Blender 5.3.1. Jika perlu, atur variabel BLENDER ke lokasi aplikasi Blender. Jika font macOS tidak ada, Blender memakai font bawaan. Untuk video lengkap gunakan Python 3 dengan numpy dan opencv-python, serta FFmpeg dengan libass dan libx264.

- `python3 produksi.py latihan` membuat outputs/Tutorial-Kalila/Latihan-Kopi.blend. Putar frame 1 sampai 80. Perhatikan gelas dan mata pada frame 1, 33 dan 65.
- `python3 produksi.py video` membuat animasi kopi pendek tanpa suara di outputs/Tutorial-Kalila/Kopi.mp4 dengan Blender dan FFmpeg.
- `python3 produksi.py uji` merender dua gambar terpisah di work/blocks/test/7.png dan work/kalila/ani/0-sip-040.png.
- `python3 produksi.py film` menjalankan contoh 21 adegan. Siapkan sendiri work/kalila/VO.wav berdurasi 94 detik yang cocok dengan teks contoh. Hasilnya ada di outputs. Proses ini membutuhkan waktu dan ruang untuk ratusan gambar. Untuk VO lain, adaptasi cerita dan waktu sesuai SKILL.md lebih dulu.

Transkripsi opsional memakai faster-whisper dengan model small yang sudah tersedia di cache lokal. Jalankan work/kalila/transcribe.py dari salinan scripts untuk menghasilkan words.json. Periksa teks lalu susun work/kalila/sub.txt dengan format detik_awal detik_akhir kalimat. Jalankan work/kalila/captions.py lalu salin cap.ass yang dihasilkan dari work/kalila ke work/blocks untuk mengganti teks contoh. Hanya versi bersubtitle yang menggunakan campuran efek suara.

Jalankan produksi.py sebagai pintu masuk. Dua file movie.py saling terkait. Bagian awal dan efek dari versi kalila dibaca oleh versi blocks.
