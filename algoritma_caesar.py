def caesar_sifrele(metin, kaydirma):
    sonuc = ""
    for harf in metin:
        if harf.isalpha():
            if harf.isupper():
                yeni = chr((ord(harf) - ord('A') + kaydirma) % 26 + ord('A'))
            else:
                yeni = chr((ord(harf) - ord('a') + kaydirma) % 26 + ord('a'))
            sonuc += yeni
        else:
            sonuc += harf
    return sonuc

def caesar_coz(metin, kaydirma):
    return caesar_sifrele(metin, -kaydirma)
