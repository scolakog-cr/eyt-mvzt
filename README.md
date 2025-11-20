# 🏥 Türkiye Sağlık Mevzuatı Düzenleyici Belge Yönetim Sistemi

> ISO 9001:2015 Kalite Yönetim Sistemi prensiplerine uygun, Türkiye'deki sağlık mevzuatını otomatik olarak toplayan, versiyonlayan ve yöneten açık kaynak sistem.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![ISO 9001](https://img.shields.io/badge/ISO-9001:2015-green.svg)](https://www.iso.org/iso-9001-quality-management.html)

---

## 📋 İçindekiler

- [Özellikler](#-özellikler)
- [Dizin Yapısı](#-dizin-yapısı)
- [Kurulum](#-kurulum)
- [Kullanım](#-kullanım)
- [Mevcut Belgeler](#-mevcut-belgeler)
- [Katkıda Bulunma](#-katkıda-bulunma)
- [Kalite Yönetim Sistemi](#-kalite-yönetim-sistemi)
- [Lisans](#-lisans)

---

## 🎯 Özellikler

### ✅ Otomatik Veri Toplama
- **Resmi Gazete** taraması (günlük)
- **mevzuat.gov.tr** entegrasyonu
- **Sağlık Bakanlığı** web sitesi takibi

### ✅ Versiyon Yönetimi
- Tüm değişikliklerin otomatik versiyonlanması
- SHA-256 hash ile içerik doğrulama
- Diff analizi ile değişiklik takibi
- Changelog otomatik güncelleme

### ✅ İlişki Analizi
- Belgeler arası referans tespiti
- Bağımlılık grafiği oluşturma
- Döngüsel bağımlılık kontrolü
- Etki analizi

### ✅ Kalite Kontrolü
- ISO 9001:2015 uyumlu süreçler
- Otomatik uyumluluk kontrolü
- Belge eksiksizliği testi
- Link geçerlilik kontrolü

### ✅ GitHub Actions Otomasyonu
- Günlük otomatik güncelleme
- Haftalık tam tarama
- Uyumluluk raporlama
- Otomatik issue oluşturma

---

## 📁 Dizin Yapısı

```
health-regulations-turkey/
├── regulations/              # Yönetmelikler
│   ├── ayakta-teshis-tedavi/
│   │   ├── current.md       # Güncel versiyon
│   │   ├── versions/        # Tüm versiyonlar
│   │   ├── metadata.json    # Metadata
│   │   └── related-documents.json
│   ├── tibbi-atiklar-kontrolu/
│   ├── ambulans-hizmetleri/
│   └── ...
│
├── laws/                    # Kanunlar
│   ├── 1219-tababet-kanunu/
│   ├── 3359-saglik-hizmetleri-temel/
│   └── ...
│
├── circulars/               # Genelgeler
│   ├── 2024/
│   └── 2025/
│
├── communiques/             # Tebliğler
│   ├── 2024/
│   └── 2025/
│
├── guidelines/              # Kılavuzlar
│   ├── tuska-standartlari/
│   └── bakanlık-kilavuzlari/
│
├── cross-references/        # İlişki Analizleri
│   ├── regulation-law-matrix.json
│   ├── dependency-graph.md
│   └── impact-analysis.json
│
├── scripts/                 # Python Script'leri
│   ├── fetchers/           # Veri toplama
│   ├── processors/         # Veri işleme
│   ├── quality/            # Kalite kontrol
│   └── main.py             # Ana orchestrator
│
├── config/                  # Konfigürasyonlar
│   ├── sources.yaml
│   ├── document-types.yaml
│   └── scraping-rules.yaml
│
├── docs/                    # Dokümantasyon
│   ├── QMS-MANUAL.md       # Kalite Yönetim Kılavuzu
│   ├── API-DOCUMENTATION.md
│   └── USER-GUIDE.md
│
└── data/                    # Veri ve Loglar
    ├── cache/
    ├── logs/
    └── compliance-report.md
```

---

## 🚀 Kurulum

### Gereksinimler

- Python 3.11+
- Git
- pip

### Adımlar

```bash
# 1. Repository'yi klonla
git clone https://github.com/your-org/health-regulations-turkey.git
cd health-regulations-turkey

# 2. Virtual environment oluştur (önerilen)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# veya
venv\Scripts\activate     # Windows

# 3. Bağımlılıkları yükle
pip install -r requirements.txt

# 4. İlk kurulumu yap
python scripts/main.py --initial-setup
```

---

## 📖 Kullanım

### Manuel Güncelleme

```bash
# Günlük güncelleme yap
python scripts/main.py --daily-update

# İlişki analizi çalıştır
python scripts/main.py --analyze

# Uyumluluk kontrolü yap
python scripts/main.py --check-compliance
```

### Otomatik Güncelleme

GitHub Actions ile otomatik olarak çalışır:

| Workflow | Zamanlama | İşlev |
|----------|-----------|-------|
| `daily-update.yml` | Her gün 02:00 | Yeni yayınları kontrol et ve ekle |
| `weekly-full-scan.yml` | Her Pazar 03:00 | Tam tarama ve uyumluluk kontrolü |

### Belge Erişimi

Tüm belgeler markdown formatında:

```bash
# Belge okuma
cat regulations/ayakta-teshis-tedavi/current.md

# Versiyon geçmişi
ls regulations/ayakta-teshis-tedavi/versions/

# Changelog
cat regulations/ayakta-teshis-tedavi/versions/changelog.md
```

---

## 📚 Mevcut Belgeler

### Yönetmelikler (Regulations)

- ✅ Ayakta Teşhis ve Tedavi Yapılan Özel Sağlık Kuruluşları Hakkında Yönetmelik
- ✅ Tıbbi Atıkların Kontrolü Yönetmeliği
- ✅ Ambulans ve Acil Bakım Teknikerleri Yönetmeliği
- ✅ Acil Sağlık Hizmetleri Yönetmeliği
- ✅ Eczacılar ve Eczaneler Hakkında Yönetmelik
- ✅ Yabancı Sağlık Personeli Çalışma Yönetmeliği
- ✅ Sağlık Kuruluşları Ruhsatlandırma Yönetmeliği
- ✅ Özel Hastaneler Yönetmeliği
- ⏳ Diğerleri ekleniyor...

### Kanunlar (Laws)

- ✅ 1219 sayılı Tababet ve Şuabatı San'atlarının Tarzı İcrasına Dair Kanun
- ✅ 3359 sayılı Sağlık Hizmetleri Temel Kanunu
- ✅ 3153 sayılı Radyoloji, Radyoterapi ve Nükleer Tıp Kanunu
- ✅ 5510 sayılı Sosyal Sigortalar ve Genel Sağlık Sigortası Kanunu
- ✅ 6698 sayılı Kişisel Verilerin Korunması Kanunu
- ✅ 5070 sayılı Elektronik İmza Kanunu
- ⏳ Diğerleri ekleniyor...

### Genelgeler ve Tebliğler

- 🔄 COVID-19 Genelgeleri
- 🔄 SUT Tebliğleri
- 🔄 Fiyat Tebliğleri

### Kılavuzlar

- 📖 TUSKA Standartları
- 📖 Bakanlık Uygulama Kılavuzları

---

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! Lütfen aşağıdaki adımları izleyin:

### 1. Fork ve Clone

```bash
git clone https://github.com/YOUR_USERNAME/health-regulations-turkey.git
cd health-regulations-turkey
```

### 2. Branch Oluştur

```bash
git checkout -b feature/yeni-ozellik
```

### 3. Değişiklikleri Yap

- Kod standartlarına uyun
- Test ekleyin
- Dokümantasyonu güncelleyin

### 4. Commit ve Push

```bash
git add .
git commit -m "✨ Yeni özellik: Açıklama"
git push origin feature/yeni-ozellik
```

### 5. Pull Request Oluştur

- Açıklayıcı başlık yazın
- Değişiklikleri detaylı açıklayın
- İlgili issue'ları referans gösterin

### Katkı Kuralları

- ✅ Türkçe karakter desteği
- ✅ PEP 8 Python standartları
- ✅ Meaningful commit messages
- ✅ Test coverage
- ✅ Dokümantasyon

---

## 🏆 Kalite Yönetim Sistemi

Bu proje ISO 9001:2015 standartlarına uygun olarak yönetilir.

### Kalite Politikası

1. **Doğruluk**: Tüm belgeler resmi kaynaklardan alınır
2. **Güncellik**: 24 saat içinde güncelleme
3. **Şeffaflık**: Tüm değişiklikler kayıt altında
4. **Erişilebilirlik**: Açık kaynak ve ücretsiz
5. **Sürekli İyileştirme**: PDCA döngüsü

### Denetim ve Raporlama

- 📊 Günlük otomatik kontrol
- 📈 Haftalık uyumluluk raporu
- 📋 Aylık sistem denetimi
- 🎯 Yıllık ISO 9001 denetimi

Detaylı bilgi: [QMS Manual](docs/QMS-MANUAL.md)

---

## 🔗 İlgili Projeler

- [health-regulation-api](https://github.com/your-org/health-regulation-api) - REST API servisi
- [health-regulation-web](https://github.com/your-org/health-regulation-web) - Web arayüzü
- [health-regulation-mobile](https://github.com/your-org/health-regulation-mobile) - Mobil uygulama

---

## 📞 İletişim ve Destek

- **Issues**: [GitHub Issues](https://github.com/your-org/health-regulations-turkey/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-org/health-regulations-turkey/discussions)
- **Email**: health-regulations@example.com

---

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

## 🙏 Teşekkürler

- T.C. Resmi Gazete
- T.C. Mevzuat Bilgi Sistemi
- Sağlık Bakanlığı
- Açık kaynak topluluk katkıcıları

---

## 📈 İstatistikler

![GitHub stars](https://img.shields.io/github/stars/your-org/health-regulations-turkey?style=social)
![GitHub forks](https://img.shields.io/github/forks/your-org/health-regulations-turkey?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/your-org/health-regulations-turkey?style=social)

---

**Son Güncelleme**: 2025-01-19
**Versiyon**: 1.0.0
**Durum**: 🟢 Aktif Geliştirme