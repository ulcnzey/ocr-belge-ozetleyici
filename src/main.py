import os
import sys
import tkinter as tk
from tkinter import filedialog
from ocr_motoru import metin_cikar
from ozetleyici import metni_ozetle


def belgeyi_isle(gorsel_yolu: str, cikti_klasoru: str = "cikti") -> None:
    """Görselden OCR ile metin çıkarır, özetler ve sonucu dosyaya kaydeder."""
    print(f"\n1/2 Görsel okunuyor (OCR): {gorsel_yolu}")
    ham_metin = metin_cikar(gorsel_yolu, dil="tur")

    print("2/2 Özet hazırlanıyor (Ollama - qwen2.5:3b)...")
    ozet = metni_ozetle(ham_metin)

    os.makedirs(cikti_klasoru, exist_ok=True)
    dosya_adi = os.path.splitext(os.path.basename(gorsel_yolu))[0]
    cikti_yolu = os.path.join(cikti_klasoru, f"{dosya_adi}_ozet.txt")

    icerik = (
        "=== OCR İLE OKUNAN HAM METİN ===\n"
        f"{ham_metin}\n\n"
        "=== YAPAY ZEKA ÖZETİ ===\n"
        f"{ozet}\n"
    )

    with open(cikti_yolu, "w", encoding="utf-8") as f:
        f.write(icerik)

    print("\n" + ozet)
    print(f"\nTam sonuç kaydedildi: {cikti_yolu}")


def dosya_sec() -> str:
    """Argüman verilmediyse Windows dosya seçme penceresi açar."""
    if len(sys.argv) > 1:
        return sys.argv[1].strip().lstrip("&").strip().strip('"').strip("'")

    pencere = tk.Tk()
    pencere.withdraw()  # Boş ana pencereyi gizle
    pencere.attributes("-topmost", True)  # Seçim penceresini en öne getir

    secilen_dosya = filedialog.askopenfilename(
        title="Özetlenecek görseli seçin",
        filetypes=[
            ("Görsel Dosyaları", "*.png *.jpg *.jpeg *.bmp *.webp *.tiff"),
            ("Tüm Dosyalar", "*.*"),
        ],
    )
    pencere.destroy()
    return secilen_dosya


if __name__ == "__main__":
    hedef_dosya = dosya_sec()

    if not hedef_dosya:
        print("Herhangi bir görsel seçilmedi. İşlem iptal edildi.")
        sys.exit(0)

    if not os.path.exists(hedef_dosya):
        print(f"Hata: Görsel bulunamadı -> {hedef_dosya}")
        sys.exit(1)

    belgeyi_isle(hedef_dosya)