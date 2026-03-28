# Kullanım Klavuzu (Usage Guide)

Bu araç, komut satırı üzerinden (CLI) çalıştırılacak biçimde tasarlanmıştır.

## Parametreler:
- `-f`, `--file` (Zorunlu): Analiz edilecek hedeflenen dosya yolu.
- `-o`, `--output` (İsteğe bağlı): Analiz raporunun kaydedileceği JSON dosyasının yolu.

## Örnekler:
Yalnızca terminal üzerinde analiz sonuçlarını görüntüleme:
```bash
python src/extractor.py -f samples/sample.jpg
```

Çıktıları JSON rapor formatında `reports/` klasörüne kaydetme:
```bash
python src/extractor.py -f samples/secret.docx -o reports/secret_meta.json
```

## Çıktı Renkleri (Terminal)
- `[+]` **Yeşil**: Başarılı okunan meta veri bulguları ve doğrulamalar.
- `[*]` **Mavi/Mavi-Yeşil (Cyan)**: Standart bilgilendirmeler ve süreç adımları.
- `[!]` **Sarı**: Uyarı mesajları (örneğin belgede meta veri veya EXIF konum verisi bulunmaması durumu).
- `[-]` **Kırmızı**: Hata mesajları (dosya bulunamadı, erişim engellendi veya okuma metodu hatası).
