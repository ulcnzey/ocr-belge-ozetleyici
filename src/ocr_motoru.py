import os
from PIL import Image, ImageEnhance
import pytesseract

# Windows'ta Tesseract'ın varsayılan kurulum yolu
VARSAYILAN_TESSERACT = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
if os.path.exists(VARSAYILAN_TESSERACT):
    pytesseract.pytesseract.tesseract_cmd = VARSAYILAN_TESSERACT


def goruntuyu_hazirla(gorsel: Image.Image) -> Image.Image:
    """Okuma doğruluğunu artırmak için görseli gri tonlamaya çevirir ve kontrastı artırır."""
    gri = gorsel.convert("L") 
    kontrastli = ImageEnhance.Contrast(gri).enhance(1.8)
    return kontrastli


def metin_cikar(gorsel_yolu: str, dil: str = "tur") -> str:
    """Verilen görsel dosyasından OCR ile metin çıkarır."""
    if not os.path.exists(gorsel_yolu):
        raise FileNotFoundError(f"Görsel bulunamadı: {gorsel_yolu}")

    ham_gorsel = Image.open(gorsel_yolu)
    hazir_gorsel = goruntuyu_hazirla(ham_gorsel)

    metin = pytesseract.image_to_string(hazir_gorsel, lang=dil)
    return metin.strip()


if __name__ == "__main__":
    ornek_yol = os.path.join("ornek_belgeler", "test.png")
    print("Görsel okunuyor...\n")
    sonuc = metin_cikar(ornek_yol)
    print(sonuc)