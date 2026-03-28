<div align="center">
  <h1>🔍 Forensic Metadata Extractor</h1>
  <p>
    <b>Adli Bilişim Uzmanları ve Siber Güvenlik Analistleri için Profesyonel Meta Veri Analiz Aracı</b>
  </p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.8%2B-blue.svg" alt="Python Version" />
    <img src="https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-success" alt="Supported OS" />
    <img src="https://img.shields.io/badge/Maintained%3F-Yes-green.svg" alt="Maintained" />
    <img src="https://img.shields.io/badge/Author-Muhammet%20Özkaya-orange" alt="Author" />
  </p>
</div>

<hr/>

> **Forensic Metadata Extractor**, şüpheli dosyaların gizli bilgilerini ortaya çıkararak siber olayların aydınlatılmasına yardımcı olur. E-posta yoluyla gelen zararlı yazılımlar, sızdırılan dokümanlar veya kaynağı belirsiz medya dosyaları üzerinde derinlemesine analiz yapar.

## ✨ Öne Çıkan Özellikler

- 📸 **Görüntü Analizi (EXIF & GPS):** JPG, PNG vb. formatlardaki EXIF verilerini eksiksiz çıkarır. Elde edilen GPS koordinatlarını otomatik olarak **Google Maps bağlantısına** dönüştürerek olayın fiziksel lokasyonunu (OSINT) tespit eder.
- 📄 **Belge İncelemesi (PDF & DOCX):** PDF belgeleri için *Yazar, Oluşturma Tarihi, Uygulama ve Sayfa Sayısı* bilgilerini; Word (DOCX) belgeleri içinse *Yazar, Şirket, Düzenleme Süresi ve Revizyon* geçmişini tespit eder.
- 🕵️‍♂️ **Gerçek Dosya Türü Tespiti (Magic Bytes):** Saldırganlar tarafından uzantısı gizlenmiş veya bilerek değiştirilmiş (*extension spoofing*) şüpheli dosyaları kendi dijital imzasından (*magic bytes*) yakalayarak gerçek formatını ifşa eder.
- 🎬 **Medya Çözümlemesi:** MP4, MP3 vb. medya dosyalarının süre, çözünürlük, codec ve boyut analizlerini yapar.
- 📊 **Standart ve Güvenilir Raporlama:** Tüm bulgular yasal delil zinciri (*chain of custody*) süreçlerine uygun olarak `-o` parametresi ile **JSON** formatında detaylıca raporlanır. Renkli terminal arayüzü (CLI) ise analiste okunaklı ve estetik sonuçlar sunar.

---

## 🛠️ Kurulum

Sisteminize kurmak için aşağıdaki adımları sırasıyla terminalinizde çalıştırın:

```bash
# Repoyu bilgisayarınıza kopyalayın
git clone https://github.com/muhammetozkaya/metadata-extractor.git

# Proje dizinine giriş yapın
cd metadata-extractor

# Gerekli kütüphane ve bağımlılıkları yükleyin
pip install -r requirements.txt
```

---

## 📖 Gerçek DFIR Senaryoları (Kullanım Durumları)

<details>
<summary><b>🚨 Senaryo 1: Dosya Uzantısı Maskeleme (Extension Spoofing)</b></summary>
<br/>
Saldırganlar çoğunlukla zararlı bir çalıştırılabilir (".exe" vb.) dosyayı e-postalara ".pdf", ".jpg" veya ".docx" gibi masum görünen sahte uzantılar ekleyerek gizler. <b>Forensic Metadata Extractor</b>, analiz aşamasında işletim sisteminin dosya uzantısına değil <code>magic bytes</code> (dosya imzasına) bakmasını sağlar ve asıl dosya tipini terminalde güvenilir bir şekilde ifşa eder.
</details>

<details>
<summary><b>🌍 Senaryo 2: Sızdırılan Görüntülerin (GPS & OSINT) Analizi</b></summary>
<br/>
Belirli bir kurum ya da kişi hakkında internete sızdırılan resimler (arka plan veya evrak fotoğrafları) gizli meta veri (EXIF) kırıntıları taşıyabilir. Araç bu koordinatları otomatik olarak ayıklar ve size tek tıkla dosyanın geldiği cihazın fiziksel lokasyonunu (Google Maps URL üzerinden) gösterir.
</details>

<details>
<summary><b>📑 Senaryo 3: Belge Sahteciliği (Document Forgery)</b></summary>
<br/>
Bir şirket yöneticisinin onay formunun sahtesi yayınlandığında veya hassas bir rapor dışarı çıkartıldığında; <i>"Gerçek yazar kim?"</i>, <i>"Hangi yazılımlar aracılığıyla düzenlendi?"</i>, <i>"Taslak kaç revizyondan geçti?"</i> gibi sorular kritik hale gelir. Araç <code>.pdf</code> ve <code>.docx</code> dosyalarını derinden analiz ederek belgelerdeki bu gizli kayıtları görünür kılar.
</details>

---

## 💻 Kullanım / Komutlar

Sadece parametreyi vererek terminal üzerinde detaylı ve renkli analiz sonuçlarını inceleyebilirsiniz:
```bash
python src/extractor.py -f "samples/sample.jpg"
```

Aynı zamanda `-o` veya `--output` parametresi ile yasal süreçlerde veya diğer araçlarda kullanıma hazır bir **JSON** raporu elde edebilirsiniz:
```bash
python src/extractor.py -f "samples/document.pdf" --output reports/analysis.json
```

---
<div align="center">
  <b>Author:</b> <a href="https://github.com/muhammetozkaya">Muhammet Özkaya</a>
</div>
