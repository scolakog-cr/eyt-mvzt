# 🚀 Başlangıç Kılavuzu

Türkiye Sağlık Mevzuatı Düzenleyici Belge Yönetim Sistemi'ne hoş geldiniz! Bu kılavuz, sistemi kurmak, çalıştırmak ve test etmek için adım adım talimatlar içerir.

---

## 📋 İçindekiler

1. [Sistem Gereksinimleri](#-sistem-gereksinimleri)
2. [Kurulum Adımları](#-kurulum-adımları)
3. [İlk Çalıştırma](#-ilk-çalıştırma)
4. [Test Etme](#-test-etme)
5. [Sorun Giderme](#-sorun-giderme)
6. [SSS](#-sık-sorulan-sorular)
7. [Sonraki Adımlar](#-sonraki-adımlar)

---

## 🖥️ Sistem Gereksinimleri

### Minimum Gereksinimler

- **Python**: 3.11 veya üzeri
- **Git**: 2.30 veya üzeri
- **Disk Alanı**: En az 1 GB boş alan
- **RAM**: En az 2 GB
- **İnternet**: Aktif internet bağlantısı (mevzuat indirmek için)

### Önerilen Gereksinimler

- **Python**: 3.12
- **Disk Alanı**: 5 GB boş alan (büyüme için)
- **RAM**: 4 GB veya üzeri

### Kontrol Etme

```bash
# Python versiyonu
python --version
# veya
python3 --version

# Git versiyonu
git --version

# pip versiyonu
pip --version
# veya
pip3 --version
```

**Beklenen çıktı:**
```
Python 3.11.0 (veya üzeri)
git version 2.30.0 (veya üzeri)
pip 23.0 (veya üzeri)
```

---

## 📥 Kurulum Adımları

### Adım 1: Repository'yi Klonlayın

```bash
# HTTPS ile klonlama
git clone https://github.com/scolakog-cr/eyt-mvzt.git

# Dizine geçiş
cd eyt-mvzt
```

**Alternatif: SSH ile klonlama**
```bash
git clone git@github.com:scolakog-cr/eyt-mvzt.git
cd eyt-mvzt
```

**Doğrulama:**
```bash
ls -la
```

Şu dosyaları görmelisiniz: `README.md`, `requirements.txt`, `scripts/`, `config/`, vb.

---

### Adım 2: Virtual Environment Oluşturun (ÖNERİLEN)

Virtual environment, proje bağımlılıklarını sistem Python'undan izole eder.

#### Linux/macOS

```bash
# Virtual environment oluştur
python3 -m venv venv

# Aktif et
source venv/bin/activate

# Başarılı olduğunu doğrula (prompt'ta (venv) görmelisiniz)
which python
```

#### Windows (Command Prompt)

```cmd
# Virtual environment oluştur
python -m venv venv

# Aktif et
venv\Scripts\activate.bat

# PowerShell için
# venv\Scripts\Activate.ps1
```

#### Windows (PowerShell)

```powershell
# Execution policy hatası alırsanız
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Virtual environment oluştur
python -m venv venv

# Aktif et
venv\Scripts\Activate.ps1
```

**Doğrulama:**
```bash
# Virtual environment aktif mi?
which python  # Linux/Mac
where python  # Windows

# Python yolu venv içinde olmalı
```

---

### Adım 3: Bağımlılıkları Yükleyin

```bash
# Tüm gereksinimleri yükle
pip install -r requirements.txt

# Yüklemeyi doğrula
pip list
```

**Beklenen paketler:**
- requests
- beautifulsoup4
- pypdf
- PyYAML
- lxml
- pandas
- tqdm
- ve diğerleri...

#### Sorun: pip yavaş çalışıyor

```bash
# pip önbelleğini temizle
pip cache purge

# Mirror kullan (Türkiye için)
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# veya pip'i güncelle
pip install --upgrade pip
```

#### Sorun: SSL/TLS hataları

```bash
# SSL doğrulamasını devre dışı bırak (GÜVENLİ DEĞİL - sadece test için)
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt

# Veya sertifikaları güncelle
pip install --upgrade certifi
```

---

## 🎬 İlk Çalıştırma

### İlk Kurulum Komutunu Çalıştırın

İlk kurulum komutu, temel sağlık mevzuatını Resmi Gazete ve mevzuat.gov.tr'den çekecektir.

```bash
# Script'in olduğu dizine geç (eğer değilseniz)
cd eyt-mvzt

# İlk kurulum komutunu çalıştır
python scripts/main.py --initial-setup
```

**Beklenen Çıktı:**

```
🚀 İlk kurulum başlatılıyor...

📄 ayakta-teshis-tedavi çekiliyor...
✓ ayakta-teshis-tedavi başarıyla işlendi

📄 tibbi-atiklar-kontrolu çekiliyor...
✓ tibbi-atiklar-kontrolu başarıyla işlendi

📄 ambulans-hizmetleri çekiliyor...
✓ ambulans-hizmetleri başarıyla işlendi

📄 acil-saglik-hizmetleri çekiliyor...
✓ acil-saglik-hizmetleri başarıyla işlendi

⚖️  tababet-kanunu kanunu çekiliyor...
✓ tababet-kanunu başarıyla işlendi

⚖️  saglik-hizmetleri-temel kanunu çekiliyor...
✓ saglik-hizmetleri-temel başarıyla işlendi

🔗 İlişki analizi yapılıyor...

✅ Uyumluluk kontrolü yapılıyor...
📊 Uyumluluk raporu oluşturuldu: data/compliance-report.md

✨ İlk kurulum tamamlandı!
```

### İlk Kurulum Ne Kadar Sürer?

- **Hızlı İnternet**: 5-10 dakika
- **Orta Hız İnternet**: 10-20 dakika
- **Yavaş İnternet**: 20-30 dakika

**Not:** İlk kurulum sırasında:
- Web istekleri yapılır (rate limiting nedeniyle yavaş olabilir)
- Çok sayıda dosya oluşturulur
- Dizin yapısı kurulur

---

## 🧪 Test Etme

### Test 1: Dizin Yapısını Kontrol Edin

```bash
# Oluşturulan dizinleri kontrol et
ls -R regulations/
ls -R laws/
```

**Beklenen Çıktı:**
```
regulations/ayakta-teshis-tedavi:
current.md  metadata.json  related-documents.json  versions/

regulations/ayakta-teshis-tedavi/versions:
2025-01-19.md  changelog.md
```

### Test 2: Metadata Dosyalarını Kontrol Edin

```bash
# Bir metadata dosyasını incele
cat regulations/ayakta-teshis-tedavi/metadata.json
```

**Beklenen Format:**
```json
{
  "document_name": "ayakta-teshis-tedavi",
  "versions": [
    {
      "date": "2025-01-19",
      "hash": "a1b2c3d4e5f6...",
      "metadata": {
        "publication_date": "2025-01-19"
      }
    }
  ],
  "current_version": "2025-01-19",
  "last_updated": "2025-01-19T10:30:00"
}
```

### Test 3: Belge İçeriğini Kontrol Edin

```bash
# Bir belgeyi görüntüle
head -n 50 regulations/ayakta-teshis-tedavi/current.md
```

**Markdown formatında** düzenlenmiş mevzuat metni görmelisiniz.

### Test 4: İlişki Analizi Çıktısını Kontrol Edin

```bash
# İlişki matrisini kontrol et
cat cross-references/regulation-law-matrix.json

# Bağımlılık grafiğini kontrol et
cat cross-references/dependency-graph.md
```

### Test 5: Uyumluluk Raporunu İnceleyin

```bash
# Uyumluluk raporunu görüntüle
cat data/compliance-report.md
```

**İdeal Çıktı:**
```markdown
# Uyumluluk Raporu
Tarih: 2025-01-19 10:30:00

## Özet
Toplam Sorun: 0
- Yüksek Öncelikli: 0
- Orta Öncelikli: 0
- Düşük Öncelikli: 0
```

### Test 6: Manuel Komutları Çalıştırın

```bash
# Günlük güncelleme testi
python scripts/main.py --daily-update

# İlişki analizi testi
python scripts/main.py --analyze

# Uyumluluk kontrolü testi
python scripts/main.py --check-compliance
```

Her komut hatasız çalışmalı ve ilgili çıktıları üretmelidir.

---

## 🔧 Sorun Giderme

### Sorun 1: ModuleNotFoundError

**Hata:**
```
ModuleNotFoundError: No module named 'requests'
```

**Çözüm:**
```bash
# Virtual environment aktif mi kontrol et
which python  # venv içinde olmalı

# Bağımlılıkları yeniden yükle
pip install -r requirements.txt

# Belirli paketi yükle
pip install requests beautifulsoup4 pypdf PyYAML
```

### Sorun 2: Import Error - yaml

**Hata:**
```
ImportError: No module named 'yaml'
```

**Çözüm:**
```bash
# PyYAML'i yükle
pip install PyYAML

# Alternatif
pip install pyyaml
```

### Sorun 3: Permission Denied (Linux/Mac)

**Hata:**
```
PermissionError: [Errno 13] Permission denied: '/path/to/file'
```

**Çözüm:**
```bash
# Dizin izinlerini kontrol et
ls -la

# Gerekirse sahipliği düzelt
sudo chown -R $USER:$USER .

# Script'e execute izni ver
chmod +x scripts/main.py
```

### Sorun 4: Network/Connection Errors

**Hata:**
```
requests.exceptions.ConnectionError: HTTPSConnectionPool
```

**Çözüm:**

```bash
# 1. İnternet bağlantısını kontrol et
ping google.com

# 2. DNS ayarlarını kontrol et
# /etc/resolv.conf düzenle (Linux)

# 3. Proxy kullanıyorsanız
export http_proxy="http://proxy.example.com:8080"
export https_proxy="https://proxy.example.com:8080"

# 4. Timeout süresini artır
# config/sources.yaml dosyasında timeout değerini artırın
```

### Sorun 5: Rate Limiting (429 Too Many Requests)

**Hata:**
```
HTTP 429: Too Many Requests
```

**Açıklama:** Resmi Gazete veya mevzuat.gov.tr API'sinden çok fazla istek yapıldı.

**Çözüm:**

```bash
# 1. Bekleme sürelerini artır
# config/scraping-rules.yaml dosyasını düzenle

scraping_rules:
  resmi_gazete:
    rate_limit:
      requests_per_second: 0.5  # Daha yavaş yap
      retry_attempts: 5
      backoff_factor: 3  # Daha uzun bekle

# 2. Kademeli çalıştır (tüm belgeler yerine birkaç tane)
# scripts/main.py içinde regulation listesini azalt

# 3. Cache'i kontrol et
ls -la data/cache/
# Eğer varsa, cached veriler kullanılacak
```

### Sorun 6: PDF Processing Errors

**Hata:**
```
pypdf.errors.PdfReadError: Could not read PDF file
```

**Çözüm:**

```bash
# 1. pypdf versiyonunu kontrol et
pip show pypdf

# 2. Güncelle
pip install --upgrade pypdf

# 3. Alternatif: PyPDF2 kullan
pip install PyPDF2
# scripts/fetchers/pdf_to_markdown.py dosyasında import'u değiştir
```

### Sorun 7: Empty/Missing Data

**Sorun:** İlk kurulum tamamlandı ama hiç belge indirilmedi.

**Muhtemel Nedenler:**
1. Network bağlantısı yok
2. Web siteleri değişti (HTML yapısı)
3. Rate limiting

**Çözüm:**

```bash
# 1. Verbose mode ile çalıştır (debugging)
# main.py içine logging ekle

import logging
logging.basicConfig(level=logging.DEBUG)

# 2. Manuel test et
python3 -c "
import requests
from bs4 import BeautifulSoup
url = 'https://www.resmigazete.gov.tr'
response = requests.get(url)
print(response.status_code)
"

# 3. Log dosyalarını kontrol et
tail -f data/logs/scraping.log
```

### Sorun 8: JSON Decode Error

**Hata:**
```
json.decoder.JSONDecodeError: Expecting value
```

**Çözüm:**

```bash
# Bozuk JSON dosyasını bul ve düzelt
find . -name "*.json" -exec python3 -m json.tool {} \; 2>&1 | grep -v "Expecting"

# Bozuk dosyayı sil ve yeniden oluştur
rm regulations/ayakta-teshis-tedavi/metadata.json
python scripts/main.py --initial-setup
```

### Sorun 9: Git Issues

**Sorun:** Git push/pull hataları

```bash
# Git yapılandırmasını kontrol et
git config --list

# Kullanıcı bilgilerini ayarla
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Remote'u kontrol et
git remote -v

# Branch'i kontrol et
git branch -a
```

---

## ❓ Sık Sorulan Sorular

### S: İlk kurulum ne kadar veri indirir?

**C:** İlk kurulum yaklaşık **50-100 MB** veri indirir (önbelleksiz). Zamanla bu 500 MB - 1 GB'a ulaşabilir.

---

### S: Sistemin çalıştığını nasıl anlarım?

**C:** Şu kontrolleri yapın:

```bash
# 1. Dizinler oluşturuldu mu?
ls regulations/ laws/

# 2. Dosyalar var mı?
find regulations/ -name "current.md" | wc -l
# En az 4-5 dosya olmalı

# 3. Metadata geçerli mi?
python3 -m json.tool regulations/*/metadata.json

# 4. Uyumluluk raporu var mı?
cat data/compliance-report.md
```

---

### S: Güncellemeleri manuel mi otomatik mi çalıştırmalıyım?

**C:** Her ikisi de mümkün:

**Manuel (geliştirme için):**
```bash
python scripts/main.py --daily-update
```

**Otomatik (production için):**
- GitHub Actions otomatik çalışır (günlük saat 02:00 UTC)
- `.github/workflows/daily-update.yml` aktif olmalı

---

### S: Hangi belgeleri destekliyor?

**C:** Şu anda desteklenen belgeler:

**Yönetmelikler:**
- Ayakta Teşhis ve Tedavi
- Tıbbi Atıkların Kontrolü
- Ambulans Hizmetleri
- Acil Sağlık Hizmetleri
- Eczacılar ve Eczaneler
- Yabancı Sağlık Personeli
- Sağlık Tesisleri Ruhsatlandırma

**Kanunlar:**
- 1219 Tababet Kanunu
- 3359 Sağlık Hizmetleri Temel
- 3153 Radyoloji/Fizyoterapi
- 5510 Sosyal Sigortalar
- 6698 KVKK
- 5070 Elektronik İmza

Yeni belgeler `config/document-types.yaml` dosyasından eklenebilir.

---

### S: Mevzuat güncel değilse ne yapmalıyım?

**C:**

```bash
# Manuel güncelleme yap
python scripts/main.py --daily-update

# Belirli bir belgeyi yeniden indir
# (Gelecekte eklenecek özellik)

# Veya GitHub Actions'ı manuel tetikle
# Repository > Actions > daily-update > Run workflow
```

---

### S: Sistemi nasıl durdurabilirim?

**C:**

```bash
# Çalışan script varsa Ctrl+C ile durdur

# Virtual environment'tan çık
deactivate

# GitHub Actions'ı devre dışı bırak
# .github/workflows/*.yml dosyalarını sil veya devre dışı bırak
```

---

### S: Veriler nerede saklanıyor?

**C:** Dizin yapısı:

```
regulations/         # Yönetmelikler
laws/                # Kanunlar
circulars/           # Genelgeler
communiques/         # Tebliğler
cross-references/    # İlişki analizleri
data/
  ├── cache/         # Geçici cache (silinebilir)
  ├── logs/          # Log dosyaları
  └── compliance-report.md
```

---

## 🎯 Sonraki Adımlar

### 1. GitHub Actions'ı Aktif Edin

Repository ayarlarından GitHub Actions'ı etkinleştirin:

1. GitHub repository > Settings > Actions
2. "Allow all actions and reusable workflows" seçin
3. Workflows otomatik çalışmaya başlayacak

### 2. İlk Uyumluluk Raporunu İnceleyin

```bash
cat data/compliance-report.md
```

Sorunları düzeltin ve sistemi optimize edin.

### 3. Konfigürasyonu Özelleştirin

```bash
# Kaynak ayarlarını düzenle
nano config/sources.yaml

# Belge tiplerini ekle/düzenle
nano config/document-types.yaml

# Scraping kurallarını ayarla
nano config/scraping-rules.yaml
```

### 4. Katkıda Bulunun

- Yeni belgeler ekleyin
- Hata düzeltmeleri yapın
- Dokümantasyonu geliştirin
- Issue açın veya PR gönderin

### 5. Monitoring Kurun

```bash
# Log dosyalarını izle
tail -f data/logs/scraping.log

# Uyumluluk raporunu düzenli kontrol et
watch -n 3600 cat data/compliance-report.md
```

### 6. API ve Web Arayüzü (Gelecekte)

- REST API geliştir
- Web dashboard oluştur
- Elasticsearch entegrasyonu

---

## 📚 Ek Kaynaklar

- **README.md**: Genel proje bilgisi
- **docs/QMS-MANUAL.md**: ISO 9001:2015 Kalite Yönetim Kılavuzu
- **CHANGELOG.md**: Versiyon geçmişi
- **config/**: Tüm konfigürasyon dosyaları

---

## 🆘 Yardım Alın

Sorun yaşıyorsanız:

1. **Dokümantasyonu kontrol edin**: Bu dosya ve README.md
2. **Logları inceleyin**: `data/logs/scraping.log`
3. **Issue açın**: [GitHub Issues](https://github.com/scolakog-cr/eyt-mvzt/issues)
4. **Discussion başlatın**: [GitHub Discussions](https://github.com/scolakog-cr/eyt-mvzt/discussions)

---

## ✅ Kontrol Listesi

Kurulumu tamamladıktan sonra bu listeyi işaretleyin:

- [ ] Python 3.11+ yüklü
- [ ] Repository klonlandı
- [ ] Virtual environment oluşturuldu ve aktif edildi
- [ ] Bağımlılıklar yüklendi (`pip install -r requirements.txt`)
- [ ] İlk kurulum çalıştırıldı (`python scripts/main.py --initial-setup`)
- [ ] Belgeler indirildi (regulations/, laws/ dizinleri dolu)
- [ ] Metadata dosyaları oluşturuldu
- [ ] Uyumluluk raporu oluşturuldu
- [ ] Manuel komutlar test edildi
- [ ] GitHub Actions aktif edildi
- [ ] İlk commit yapıldı

---

**Tebrikler!** Türkiye Sağlık Mevzuatı Düzenleyici Belge Yönetim Sistemi başarıyla kuruldu. 🎉

**Son Güncelleme:** 2025-01-19
**Versiyon:** 1.0.0
