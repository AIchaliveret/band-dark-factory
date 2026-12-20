# PLAN JOB #2 - VIRA MID PUBLISH

## Tujuan
Podcast gratis. Penghasilan dari langganan maskot per bulan:
- Rp5rb maskot custom tidak gerak
- Rp10rb maskot gerak dari kita
- Rp15rb maskot custom gerak

## Kepemilikan
- Halaman 1 Neural Index = milik kita saja, tidak dibagikan
- Halaman 2 Index Classic = milik kita saja, tidak dibagikan
- Halaman 3 Act/Publish = terinstall di pengguna
- Hasil Halaman 1-2 dikirim ke Halaman 3 pengguna
- Paket Halaman 1-2 untuk orang lain = langganan tingkat atas, nanti

## Yang dibangun: publish.html
1. Tampilan vertikal 9:16 untuk TikTok/Reels/Shorts
2. Header: VIRA MID - XAUUSD LIVE
3. Area chart/level/kalender ekonomi
4. Teks siaran berjalan dari operator
5. Slot maskot kanan bawah:
   gratis maskot VIRA, berbayar maskot pengguna sesuai paket
6. Tombol REC + unduh video hasil rekaman
7. Disclaimer tampil di layar:
   Konten edukasi dan observasi pasar, bukan ajakan transaksi.
   Keputusan dan risiko ada di masing-masing.
8. Halaman klik-setuju aturan pakai sebelum Publish aktif:
   pengguna bertanggung jawab atas siarannya sendiri

## Urutan kerja
1. publish.html jalan lokal di laptop, tes rekam 60 detik
2. Tes maskot gerak dan tidak gerak di slot kanan bawah
3. Upload ke GitHub repo VIRA MID
4. GitHub Pages jadi link install untuk pengguna
5. Langganan maskot: pembayaran dan aktivasi paket

## Status
PLAN READY FOR CHECKER
Architect dan Builder Band gagal runtime: antigravity tidak terinstall.
Plan ditulis manual, menunggu Checker atau pemeriksaan manual.

## Layar Publish, kamera penyiar, HUD
- Mode Layar Publish: panel hilang, hanya panggung yang tampil dan tertangkap REC. Pintas F dan R.
- Kamera Penyiar: wajah penyiar tampil lingkaran emas, maskot di kanan.
- HUD Fullscreen Penyiar: penyiar memenuhi layar, grafik chart dan harga meniban, kotak report 01 Teori, 02 Observasi, 03 Opini semi transparan, maskot meniban kanan bawah, ticker dan disclaimer tetap tampil.
- Sistem pengguna: pemirsa install PWA di HP atau laptop, siaran promosi sendiri seperti TikTok Live, room publik, tamu bicara bersama, teruskan RTMP ke TikTok dan sosmed, terhubung Podcast Master yang memantau semua room tanpa harus hadir.
- Tugas sistem dan HUD sudah dikirim ke agents di Band, Architect, Builder, Checker. Hari Minggu tidak ada aktivitas session, besok baru aktif.
- Kendala tersisa: gerakan tangan kaki maskot belum engsel asli, fullscreen masih melebar landscape belum tegak 9:16 di tengah, custom foto masih berlatar.
