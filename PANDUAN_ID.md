# Panduan Memulai GVidra dari HP Android

Paket ini berisi kerangka repository GVidra. Kamu belum perlu memasang Android NDK di HP karena kompilasi akan dijalankan oleh GitHub Actions.

## 1. Buat repository kosong

1. Buka GitHub dan pilih **New repository**.
2. Isi nama repository: `GVidra`.
3. Pilih **Public** jika memang ingin mengembangkan proyek secara terbuka.
4. Jangan centang opsi untuk membuat README, `.gitignore`, atau License karena semuanya sudah ada di paket ini.
5. Buat repository.

## 2. Ekstrak paket di HP

1. Unduh dan ekstrak `GVidra_GitHub_Starter.zip`.
2. Buka Termux dan jalankan:

   ```sh
   termux-setup-storage
   pkg update
   pkg install git unzip
   ```

3. Masuk ke folder hasil ekstraksi. Contoh jika file ZIP berada di folder Downloads:

   ```sh
   cd ~/storage/downloads/GVidra-GitHub-Starter
   ```

   Sesuaikan lokasi folder jika kamu mengekstraknya di tempat lain.

## 3. Kirim semua file ke GitHub

Jalankan dari folder `GVidra-GitHub-Starter`:

```sh
git init -b main
git add .
git commit -m "Initial GVidra Android native mod scaffold"
git remote add origin https://github.com/USERNAME/GVidra.git
git push -u origin main
```

Ganti `USERNAME` dengan username GitHub milikmu. Saat Git meminta autentikasi, ikuti alur HTTPS GitHub langsung di Termux. Jangan mengirim password atau access token kepada siapa pun dan jangan menaruh token di file proyek.

Jika Git meminta identitas commit, atur nama dan email Git:

```sh
git config --global user.name "Your GitHub Name"
git config --global user.email "YOUR_GITHUB_NOREPLY_EMAIL"
```

Gunakan email noreply GitHub atau email yang memang kamu pilih untuk commit.

## 4. Jalankan build otomatis

1. Buka repository `GVidra` di GitHub.
2. Buka tab **Actions**.
3. Pilih workflow **Android ARM64 Build**.
4. Setelah push pertama, workflow berjalan otomatis. Jika perlu, gunakan **Run workflow**.
5. Buka run yang selesai dan unduh artifact `GVidra-arm64-v8a-...`.

Artifact yang diharapkan:

- `GVidra.levipack`
- `libGVidra.so`
- `SHA256SUMS.txt`

## 5. Batasan build pertama

Build pertama hanya membuktikan bahwa kerangka native mod dapat dikompilasi dan dikemas. Fitur video belum aktif. Renderer belum diintegrasikan karena callback render Minecraft 1.26.70 belum diverifikasi. Jangan menganggap build pertama sebagai mod video yang siap dipakai.

## 6. Pemeriksaan lisensi sebelum rilis publik

Dokumentasi paket mencatat bahwa repository Preloader Android pada tag `0.2.3` tidak menampilkan file lisensi di root. Sebelum menerbitkan binary GVidra untuk publik, status izin penggunaan header SDK itu harus diklarifikasi dengan pemelihara upstream. MIT pada repository GVidra hanya melisensikan kode asli GVidra, bukan Minecraft, LeviLauncher, Preloader, atau dependency lain.
