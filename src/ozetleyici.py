import ollama


def metni_ozetle(metin: str, model: str = "qwen2.5:3b") -> str:
    """Verilen metni Ollama'daki yerel yapay zeka modeli ile Türkçe özetler."""
    if not metin or not metin.strip():
        return "Özetlenecek metin bulunamadı."

    sistem_komutu = (
        "Sen yardımcı bir belge özetleme asistanısın. "
        "Verilen metin OCR ile okunduğu için küçük yazım veya sembol hataları içerebilir; "
        "bağlamdan doğru anlamı çıkararak sadece Türkçe yanıt ver. "
        "Metinde olmayan bilgi ekleme ve kelimeleri bozmadan kullan. "
        "Yanıtını iki başlık altında ver:\n"
        "1) Kısa Özet (en fazla 3 cümle)\n"
        "2) Anahtar Maddeler (kısa maddeler halinde)"
    )

    yanit = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": sistem_komutu},
            {"role": "user", "content": f"Şu metni özetle:\n\n{metin}"},
        ],
        options={"temperature": 0.1},
    )

    return yanit["message"]["content"].strip()


if __name__ == "__main__":
    ornek_metin = (
        "Python Pillow (PIL) kütüphanesinde kullanılan enhance(1.8), bir görüntünün "
        "kontrastını, parlaklığını veya keskinliğini %80 oranında artıran bir iyileştirme "
        "fonksiyonudur. 1.0 orijinal halidir, 1.0'dan büyük değerler etkiyi artırır, "
        "1.0'dan küçük değerler ise azaltır."
    )
    print("Özet hazırlanıyor...\n")
    print(metni_ozetle(ornek_metin))