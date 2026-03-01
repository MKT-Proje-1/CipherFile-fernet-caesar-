import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
from algoritma_caesar import caesar_sifrele, caesar_coz
from algoritma_fernet import CipherFile

# Şifreleme sırası:
# Şifrele → önce Caesar uygular, sonra Fernet uygular
# Çöz     → önce Fernet çözer, sonra Caesar çözer

CAESAR_ANAHTAR = 5  # Sabit Caesar anahtarı

class CipherApp:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("CipherFile - Şifreleme Uygulaması")
        self.pencere.geometry("620x560")
        self.pencere.configure(bg="#2c3e50")
        self.pencere.resizable(False, False)
        self.cipher = CipherFile()
        self.arayuz_olustur()

    def arayuz_olustur(self):

        # ---- BAŞLIK ----
        tk.Label(
            self.pencere,
            text="🔐 CipherFile Şifreleme Uygulaması",
            font=("Arial", 16, "bold"),
            bg="#2c3e50", fg="#ecf0f1"
        ).pack(pady=15)

        tk.Label(
            self.pencere,
            text="Caesar + Fernet ile çift katmanlı şifreleme",
            font=("Arial", 10),
            bg="#2c3e50", fg="#bdc3c7"
        ).pack()

        # ---- ANAHTAR OLUŞTUR ----
        tk.Button(
            self.pencere,
            text="🔑 Fernet Anahtarı Oluştur (İlk kullanımda bir kez bas)",
            command=self.anahtar_olustur,
            bg="#f1c40f", fg="black",
            font=("Arial", 10, "bold"),
            relief="flat", cursor="hand2"
        ).pack(pady=10)

        # ---- GİRİŞ METNİ ----
        tk.Label(self.pencere, text="Metin Girin:",
                 bg="#2c3e50", fg="#ecf0f1",
                 font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(5,3))

        self.giris_kutusu = tk.Text(
            self.pencere, height=6, width=68,
            bg="#34495e", fg="#ecf0f1",
            insertbackground="white",
            font=("Consolas", 11),
            relief="flat", padx=8, pady=8
        )
        self.giris_kutusu.pack(padx=20)

        # ---- ANA BUTONLAR ----
        buton_cerceve = tk.Frame(self.pencere, bg="#2c3e50")
        buton_cerceve.pack(pady=10)

        tk.Button(buton_cerceve, text="🔒 Şifrele", command=self.sifrele,
                  bg="#e74c3c", fg="white", font=("Arial", 11, "bold"),
                  width=13, relief="flat", cursor="hand2").grid(row=0, column=0, padx=8)

        tk.Button(buton_cerceve, text="🔓 Çöz", command=self.coz,
                  bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                  width=13, relief="flat", cursor="hand2").grid(row=0, column=1, padx=8)

        tk.Button(buton_cerceve, text="🗑️ Temizle", command=self.temizle,
                  bg="#7f8c8d", fg="white", font=("Arial", 11, "bold"),
                  width=13, relief="flat", cursor="hand2").grid(row=0, column=2, padx=8)

        # ---- SONUÇ ----
        tk.Label(self.pencere, text="Sonuç:",
                 bg="#2c3e50", fg="#ecf0f1",
                 font=("Arial", 10, "bold")).pack(anchor="w", padx=20, pady=(5,3))

        self.cikis_kutusu = tk.Text(
            self.pencere, height=6, width=68,
            bg="#34495e", fg="#2ecc71",
            font=("Consolas", 11),
            relief="flat", padx=8, pady=8
        )
        self.cikis_kutusu.pack(padx=20)

        # ---- DOSYA BUTONLARI ----
        dosya_cerceve = tk.Frame(self.pencere, bg="#2c3e50")
        dosya_cerceve.pack(pady=12)

        tk.Button(dosya_cerceve, text="📂 Dosya Aç", command=self.dosya_ac,
                  bg="#8e44ad", fg="white", font=("Arial", 10, "bold"),
                  width=18, relief="flat", cursor="hand2").grid(row=0, column=0, padx=8)

        tk.Button(dosya_cerceve, text="💾 Sonucu Kaydet", command=self.dosya_kaydet,
                  bg="#d35400", fg="white", font=("Arial", 10, "bold"),
                  width=18, relief="flat", cursor="hand2").grid(row=0, column=1, padx=8)

        # ---- DURUM ----
        self.status_label = tk.Label(self.pencere, text="Durum: Hazır",
                                     bg="#2c3e50", fg="#bdc3c7", font=("Arial", 9))
        self.status_label.pack(pady=5)

    # -------------------------------------------------------
    # ŞİFRELE: Önce Caesar, sonra Fernet
    # -------------------------------------------------------
    def sifrele(self):
        metin = self.giris_kutusu.get("1.0", tk.END).strip()
        if not metin:
            messagebox.showwarning("Uyarı", "Lütfen bir metin girin!")
            return

        key = self.cipher.load_key()
        if not key:
            messagebox.showwarning("Uyarı", "Önce 🔑 Fernet Anahtarı Oluştur butonuna bas!")
            return

        try:
            # Adım 1: Caesar ile şifrele
            caesar_sonuc = caesar_sifrele(metin, CAESAR_ANAHTAR)
            # Adım 2: Fernet ile şifrele
            f = Fernet(key)
            fernet_sonuc = f.encrypt(caesar_sonuc.encode()).decode()

            self.cikis_goster(fernet_sonuc)
            self.status_label.config(text="Durum: Caesar + Fernet ile şifrelendi ✅")
        except Exception as e:
            messagebox.showerror("Hata", str(e))

    # -------------------------------------------------------
    # ÇÖZ: Önce Fernet, sonra Caesar
    # -------------------------------------------------------
    def coz(self):
        metin = self.giris_kutusu.get("1.0", tk.END).strip()
        if not metin:
            messagebox.showwarning("Uyarı", "Lütfen şifreli metni girin!")
            return

        key = self.cipher.load_key()
        if not key:
            messagebox.showwarning("Uyarı", "Anahtar dosyası bulunamadı!")
            return

        try:
            # Adım 1: Fernet ile çöz
            f = Fernet(key)
            fernet_cozulmus = f.decrypt(metin.encode()).decode()
            # Adım 2: Caesar ile çöz
            sonuc = caesar_coz(fernet_cozulmus, CAESAR_ANAHTAR)

            self.cikis_goster(sonuc)
            self.status_label.config(text="Durum: Fernet + Caesar ile çözüldü ✅")
        except Exception:
            messagebox.showerror("Hata", "Çözme başarısız! Anahtar yanlış olabilir.")

    # -------------------------------------------------------
    # DOSYA İŞLEMLERİ
    # -------------------------------------------------------
    def dosya_ac(self):
        dosya_yolu = filedialog.askopenfilename(
            title="Dosya Seç",
            filetypes=[("Metin Dosyaları", "*.txt"), ("Tüm Dosyalar", "*.*")]
        )
        if dosya_yolu:
            with open(dosya_yolu, 'r', encoding='utf-8') as f:
                icerik = f.read()
            self.giris_kutusu.delete("1.0", tk.END)
            self.giris_kutusu.insert("1.0", icerik)
            self.status_label.config(text="Durum: Dosya yüklendi.")

    def dosya_kaydet(self):
        sonuc = self.cikis_kutusu.get("1.0", tk.END).strip()
        if not sonuc:
            messagebox.showwarning("Uyarı", "Önce bir metni şifrele!")
            return
        kayit_yolu = filedialog.asksaveasfilename(
            title="Sonucu Kaydet",
            defaultextension=".txt",
            filetypes=[("Metin Dosyası", "*.txt")]
        )
        if kayit_yolu:
            with open(kayit_yolu, 'w', encoding='utf-8') as f:
                f.write(sonuc)
            messagebox.showinfo("Başarılı", f"Dosya kaydedildi:\n{kayit_yolu}")
            self.status_label.config(text="Durum: Dosya kaydedildi.")

    # -------------------------------------------------------
    # FERNET ANAHTAR OLUŞTUR
    # -------------------------------------------------------
    def anahtar_olustur(self):
        try:
            path = self.cipher.generate_key()
            messagebox.showinfo("Başarılı", f"Anahtar oluşturuldu: {path}")
            self.status_label.config(text="Durum: Fernet anahtarı oluşturuldu ✅")
        except Exception as e:
            messagebox.showerror("Hata", str(e))

    # -------------------------------------------------------
    # YARDIMCI
    # -------------------------------------------------------
    def cikis_goster(self, sonuc):
        self.cikis_kutusu.delete("1.0", tk.END)
        self.cikis_kutusu.insert("1.0", sonuc)

    def temizle(self):
        self.giris_kutusu.delete("1.0", tk.END)
        self.cikis_kutusu.delete("1.0", tk.END)
        self.status_label.config(text="Durum: Temizlendi.")
