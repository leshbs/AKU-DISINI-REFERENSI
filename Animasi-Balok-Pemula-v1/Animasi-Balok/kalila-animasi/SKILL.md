---
name: kalila-animasi
description: Buat animasi vertikal 3D bergaya balok dari foto tempat dan narasi dengan Blender, Python dan FFmpeg. Gunakan untuk vlog animasi seperti Kalila, termasuk pembuatan karakter, set, gerak, suara dan subtitle.
---

# Animasi Kalila

Baca references/Mulai.md untuk menjalankan latihan atau produksi. Salin scripts ke folder proyek baru sebelum mengubah atau menjalankan apa pun. Skrip contoh menimpa hasil dengan nama yang sama.

1. Petakan foto ke ciri lokasi seperti siluet, warna dan penanda. Gunakan references/Karakter.md untuk contoh cara mencatat proporsi relatif, aksesori dan pakaian. Sesuaikan model di work/kalila/act.py dan bentuk dasar di work/model.py dengan karakter yang disetujui pengguna.
2. Ukur panjang suara. Buat transkrip bertanda waktu dan periksa nama tempat. Susun adegan mengikuti narasi seperti references/Adegan.md. Untuk cerita baru, ubah times dan cams di work/kalila/movie.py serta nomor adegan, efek, gerakan dan waktu akhir di work/blocks/movie.py. Sesuaikan juga durasi dan isyarat bunyi di work/kalila/sound.py.
3. Bangun ulang latar di work/blocks/world.py dan properti di props.py. Cocokkan tepi membulat, sudut kamera, skala, arah cahaya dan warna dengan karakter. Uji satu adegan sebelum render panjang.
4. Animasikan pose, pandangan, benda yang dipegang dan langkah. Render karakter transparan pada 12 fps dan gabungkan di atas latar dengan kamera 24 fps. Periksa kontak tangan, kaki dan bayangan, terutama pada pergantian pose.
5. Sinkronkan suara, teks dan aksi. Cek video ekspor di awal, tengah dan akhir serta batas adegan. Laporkan file hasil dan bagian yang belum teruji.
