import os
import sys
from ocr_motoru import metin_cikar
from ozetleyici import metni_ozetle


def belgeyi_isle(gorsel_yolu: str, cikti_klasoru: str = "cikti") -> None:
    """Görselden OCR ile metin çıkarır, özetler ve sonucu dosyaya kaydeder."""
    print(f"1/2 Görsel okunuyor (OCR): {gorsel_yolu}")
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


if __name__ == "__main__":
    # Komut satırından dosya yolu verilmediyse varsayılan test görselini kullan
    hedef_dosya = sys.argv[1] if len(sys.argv) > 1 else os.path.join("ornek_belgeler", "test.png")
    belgeyi_isle(hedef_dosya)