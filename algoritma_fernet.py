import os
from cryptography.fernet import Fernet

class CipherFile:
    def __init__(self):
        self.key_file = "secret.key"

    def generate_key(self):
        """Yeni bir şifreleme anahtarı oluşturur ve dosyaya kaydeder."""
        key = Fernet.generate_key()
        with open(self.key_file, "wb") as key_file:
            key_file.write(key)
        return self.key_file

    def load_key(self):
        """Kaydedilmiş anahtarı dosyadan okur."""
        if not os.path.exists(self.key_file):
            return None
        return open(self.key_file, "rb").read()

    def encrypt_file(self, filename):
        """Verilen dosyayı şifreler."""
        key = self.load_key()
        if not key:
            raise FileNotFoundError("Anahtar dosyası bulunamadı.")

        f = Fernet(key)
        with open(filename, "rb") as file:
            file_data = file.read()
        
        encrypted_data = f.encrypt(file_data)
        output_name = filename + ".encrypted"
        
        with open(output_name, "wb") as file:
            file.write(encrypted_data)
        return output_name

    def decrypt_file(self, filename):
        """Şifrelenmiş dosyayı orijinal haline döndürür."""
        key = self.load_key()
        if not key:
            raise FileNotFoundError("Anahtar dosyası bulunamadı.")

        f = Fernet(key)
        with open(filename, "rb") as file:
            encrypted_data = file.read()

        decrypted_data = f.decrypt(encrypted_data)
        output_name = filename.replace(".encrypted", "") + ".decrypted.txt"
        
        with open(output_name, "wb") as file:
            file.write(decrypted_data)
        return output_name
