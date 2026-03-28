# Forensic Metadata Extractor

**Forensic Metadata Extractor**, adli bilişim (digital forensics) uzmanları, siber güvenlik analistleri ve olay müdahale (incident response) ekipleri için geliştirilmiş gelişmiş bir meta veri (metadata) analiz aracıdır. Bu araç, şüpheli dosyaların gizli bilgilerini ortaya çıkararak siber olayların aydınlatılmasına yardımcı olur.

## Özellikler
- **Görüntü Dosyaları (JPG, PNG vb.):** Tam EXIF verisi çıkarımı ve GPS koordinatlarını otomatik **Google Maps linkine** dönüştürme (PIL/Pillow).
- **PDF Belgeleri:** Yazar, oluşturma tarihi, uygulama, sayfa sayısı tespiti (PyPDF2).
- **Word Belgeleri (DOCX):** Yazar, şirket, düzenleme süresi ve revizyon bilgisi çıkarımı (python-docx).
- **Medya Dosyaları (MP4 vb.):** Süre, çözünürlük, codec analizi ve dosya boyut tespiti.
- **Gerçek Dosya Türü Tespiti (Magic Bytes):** Uzantısı gizlenmiş veya bilerek değiştirilmiş (spoofing) şüpheli dosyaları asıl magic signature üzerinden yakalar (python-magic).
- **Düzenli Raporlama:** Tüm bulgular renkli bir terminal ekranında (CLI) gösterilir ve yasal (veya inceleme amaçlı) delil zinciri gereksinimleri için JSON dosyası olarak raporlanabilir.

## Kurulum

```bash
git clone https://github.com/muhammetozkaya/metadata-extractor.git
cd metadata-extractor
pip install -r requirements.txt
```

## Gerçek Adli Bilişim (DFIR) Senaryoları

### 1. Dosya Uzantısı Maskeleme (Extension Spoofing) Vakaları
Saldırganlar çoğunlukla zararlı bir çalıştırılabilir (".exe" vb.) dosyayı e-postalara ".pdf", ".jpg" veya ".docx" gibi masum görünen uzantılar ekleyerek gizler. **Forensic Metadata Extractor**, sistemin dosya uzantısına değil `magic bytes` (dosya imzasına) bakmasını sağlar ve asıl dosya tipini terminalde ifşa eder.

### 2. Sızdırılan Görüntülerin (GPS & OSINT) Analizi
Belirli bir kurum ya da kişi hakkında bir foruma sızdırılan resimler (örnek: arka plan fotoğrafları, belge fotoğrafları) meta veri (EXIF) kırıntıları taşıyabilir. Araç bu koordinatları ayıklar ve size tek tıkla cihazın fiziksel lokasyonunu (Google Maps URL üzerinden) gösterir.

### 3. Belge Sahteciliği & Veri Çalınması (Document Forgery)
Bir şirket yöneticisinin onay formunun sahtesi yayınlandığında veya hassas bir rapor dışarı çıkartıldığında; "Gerçek yazar kim?", "Hangi yazılımlar aracılığıyla düzenlendi?", "Taslak kaç revizyondan geçti?" gibi sorular kritik hale gelir. Araç `.pdf` ve `.docx` dosyalarını derinden analiz ederek bu içsel şifreleri açığa çıkartır.

## Kullanım

```bash
# Sadece konsolda analiz sonuçlarını okuma
python src/extractor.py -f "samples/sample.jpg"

# JSON Çıktısı oluşturma
python src/extractor.py -f "samples/document.pdf" --output reports/analysis.json
```

---
**Author**: Muhammet Özkaya
