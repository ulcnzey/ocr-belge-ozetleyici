# OCR ve Yerel Yapay Zeka Destekli Belge Özetleyici

Görsel belgelerdeki Türkçe metinleri **Tesseract OCR** ile çevrimdışı okuyup, bilgisayarda yerel olarak çalışan **Ollama (`qwen2.5:3b`)** yapay zeka modeli ile otomatik özetleyen ve anahtar maddelere dönüştüren Python uygulaması.

Tüm işlem **%100 yerel (offline)** ortamda gerçekleşir; hiçbir belge veya veri harici bulut sunucularına gönderilmez.

<img width="1920" height="1080" alt="Code_Generated_Image" src="https://github.com/user-attachments/assets/12d2e632-7bfb-4ffc-a7f0-3171867f12e7" />


---

## Özellikler

- **Çevrimdışı Türkçe OCR:** Tesseract OCR (`tur` dil paketi) ile görsellerden (PNG, JPG, JPEG, BMP, WEBP, TIFF) metin çıkarma.
- **Otomatik Görüntü Ön İşleme:** Görselleri gri tonlamaya çevirme, koyu temalı (siyah zemin / beyaz yazı) görselleri `ImageStat` ile algılayıp `ImageOps.invert` ile otomatik ters çevirme ve kontrast artırma (`ImageEnhance`).
- **Yerel Yapay Zeka Özetleme:** Ollama üzerinde çalışan `qwen2.5:3b` modeli ile OCR kaynaklı küçük hataları bağlamdan anlayabilen, `temperature=0.1` ayarlı tutarlı Türkçe özet ve anahtar madde üretimi.
- **Kullanıcı Dostu Dosya Seçici:** Yerleşik `tkinter` penceresi ile terminalden herhangi bir klasördeki görseli tıklayarak seçme (komut satırı argümanı ile de çalıştırılabilir).
- **Kayıtlı Çıktı:** Ham OCR metni ve yapay zeka özeti, UTF-8 kodlamasıyla `cikti/<dosya_adi>_ozet.txt` dosyasına otomatik kaydedilir.

---

## Mimari ve Çalışma Akışı

```text
Görsel Seçimi (tkinter / CLI)
        │
        ▼
┌──────────────────────────────┐
│  src/ocr_motoru.py           │  Gri tonlama → Koyu tema algılama
│  (Pillow + Tesseract OCR)    │  & ters çevirme → Kontrast → OCR
└──────────────┬───────────────┘
               │ Ham Türkçe Metin
               ▼
┌──────────────────────────────┐
│  src/ozetleyici.py           │  Sistem komutu + temperature=0.1
│  (Ollama - qwen2.5:3b)       │  ile Kısa Özet & Anahtar Maddeler
└──────────────┬───────────────┘
               │
               ▼
Terminal Çıktısı + cikti/<dosya_adi>_ozet.txt
```

---

## Klasör Yapısı

```text
ocr-belge-ozetleyici/
├── cikti/                # Üretilen ham metin ve özet dosyaları (.gitignore içinde)
├── docs/
│   └── ocr_demo.gif      # Uygulama demo GIF'i
├── ornek_belgeler/       # Test için kullanılan örnek görseller
├── src/
│   ├── ocr_motoru.py     # Görüntü ön işleme ve Tesseract OCR modülü
│   ├── ozetleyici.py     # Ollama ile Türkçe metin özetleme modülü
│   └── main.py           # Dosya seçici ve uçtan uca akışı yöneten ana betik
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Gereksinimler

- **Python 3.12** *(OCR ve görüntü işleme paketleriyle kararlı uyumluluk için önerilir)*
- **Tesseract OCR** + **Türkçe (`tur`) dil paketi**
- **Ollama** + **`qwen2.5:3b`** yerel modeli

---

## Kurulum (Windows / PowerShell)

### 1. Depoyu klonlayın

```powershell
git clone [https://github.com/ulcnzey/ocr-belge-ozetleyici.git](https://github.com/ulcnzey/ocr-belge-ozetleyici.git)
cd ocr-belge-ozetleyici
```

### 2. Sanal ortamı oluşturun ve paketleri yükleyin

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> **Not:** `Activate.ps1` yetki hatası verirse önce `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` komutunu çalıştırın.

### 3. Tesseract OCR (Türkçe) kurulumu

1. [UB Mannheim Tesseract sayfasından](https://github.com/UB-Mannheim/tesseract/wiki) 64-bit Windows kurulum dosyasını indirip çalıştırın.
2. Kurulum ekranında **Additional language data (download)** altındaki **Turkish** seçeneğini mutlaka işaretleyin.
3. Kurulumu doğrulayın:

```powershell
& "C:\Program Files\Tesseract-OCR\tesseract.exe" --list-langs
```

Çıktıda `tur` görünüyorsa Türkçe OCR hazırdır.

### 4. Ollama kurulumu ve model indirme

[ollama.com/download](https://ollama.com/download) adresinden Ollama'yı kurduktan sonra modeli indirin:

```powershell
ollama pull qwen2.5:3b
```

---

## Kullanım

Sanal ortam (`venv`) aktifken:

**1. Görsel seçme penceresi ile çalıştırma (önerilen):**

```powershell
python src\main.py
```

Açılan Windows penceresinden herhangi bir görseli seçin. Özet hem ekrana yazdırılır hem de `cikti\<dosya_adi>_ozet.txt` olarak kaydedilir.

**2. Komut satırından doğrudan dosya yolu vererek çalıştırma:**

```powershell
python src\main.py ornek_belgeler\test.png
```

**3. Modülleri tek tek test etme:**

```powershell
python src\ocr_motoru.py     # Sadece ham OCR çıktısını gösterir
python src\ozetleyici.py     # Sadece Ollama özetleme modülünü test eder
```

---

## Geliştirme Süreci ve Test Gözlemleri

Bu proje geliştirilirken karşılaşılan gerçek sorunlar ve yapılan iyileştirmeler:

| Aşama | Gözlem / Sorun | Uygulanan Çözüm |
| :--- | :--- | :--- |
| **Kurulum** | Varsayılan `Python 3.15` sürümü ile `venv` içinde `pip` kurulumu (`ctypes.wintypes`) hata verdi. | Kararlı `Python 3.12` sürümüne geçildi (`py -3.12 -m venv venv`). |
| **OCR Doğruluğu** | Koyu temalı ve vurgulu ekran görüntülerinde rakam ve semboller bozuldu (`%80 → 9680/2680`). | `ImageStat` ile ortalama parlaklık ölçülüp koyu temalı görseller `ImageOps.invert` ile otomatik ters çevrildi. |
| **Hata Ayıklama** | Özette görülen `itibaki` / `çevrimiyle` ifadelerinin kaynağı belirsizdi. | Ham OCR çıktısı ayrıca incelenerek metnin doğru okunduğu, hatanın küçük dil modelinden (`qwen2.5:3b`) kaynaklandığı ayrıştırıldı. |
| **Özet Tutarlılığı** | `qwen2.5:3b` varsayılan ayarda kelimeleri zaman zaman bozuyordu. | `ollama.chat` içine `options={"temperature": 0.1}` eklendi ve sistem komutu metne sadık kalacak şekilde sıkılaştırıldı. |
| **Dosya Girişi** | PowerShell'e dosya sürüklerken eklenen `& ` öneki yol kontrolünü bozuyordu. | Yerleşik `tkinter.filedialog` ile yerel dosya seçme penceresi eklendi. |

### Bilinen Sınırlamalar

- **Stilize / italik semboller ve afişler:** Tesseract standart düz metin belgelerde yüksek doğruluk sağlar; ancak italik veya tasarım afişlerindeki büyük `%` sembollerini (`%70 → 470`, `%20 → 7020`) ve birleşik logo yazılarını zaman zaman yanlış okuyabilir.
- **Küçük yerel model:** `qwen2.5:3b` hızlı ve düşük donanım dostudur; daha karmaşık belgeler için daha büyük bir model tercih edilebilir.

---

## Gelecek Geliştirme Fikirleri

- Taranmış ve dijital çok sayfalı PDF desteği (`PyMuPDF` ile)
- Görüntü büyütme / keskinleştirme ve eğiklik düzeltme (deskew)
- Toplu klasör işleme (birden fazla görseli tek seferde özetleme)
- Web tabanlı basit bir arayüz (Streamlit veya Gradio)

---

## Not

Bu proje, **iş yeri eğitimi** kapsamında OCR mantığını, görüntü ön işleme temellerini, yerel büyük dil modeli (LLM) entegrasyonunu ve Git/GitHub iş akışlarını uygulamalı olarak öğrenmek amacıyla geliştirilmiştir.
