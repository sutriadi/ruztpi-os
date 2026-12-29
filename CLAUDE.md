# Ruztpi OS

## Isi image

Tidak semua aplikasi Ruztpi masuk image. Yang terpasang bawaan adalah desktop (`rdesk`) dan 16 aplikasi:
`rfm rcalc rcontrol rterm rpad rpv rpaint rbrowse rpdf rclock rapk rtask rdisk rplay rmail rsol`.
Player (`rplay`) dibawa tanpa dependensi video; pengguna mengaktifkannya sendiri. Untuk game, cukup Solitaire.

Dipasang terpisah lewat APK Manager: `rscan rshare rtype rarena rmberry redu rblocks rquran rdrawen rjigcard ruztpi-education rvkbd` dan seri ArtCraft
(`ruztpi-wordcraft`, `ruztpi-gridcraft`, `ruztpi-deckcraft`).

Aplikasi baru tidak otomatis masuk image; tanyakan dulu kepada pemilik proyek. Yang bawaan ditambahkan ke
`PKGS_RUZTPI` di `build.sh`, `ci/verify-rootfs.sh`, README, dan daftar aplikasi di `site/data/id.json`
dan `site/data/en.json` (jumlahnya dihitung sendiri). Situs diterbitkan setelah image yang sesuai dirilis.
