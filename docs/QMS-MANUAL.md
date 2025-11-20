# Kalite Yönetim Sistemi Kılavuzu
## Türkiye Sağlık Mevzuatı Düzenleyici Belge Yönetim Sistemi

**Versiyon:** 1.0
**Son Güncelleme:** 2025-01-19
**ISO Standardı:** ISO 9001:2015

---

## 1. Kapsam ve Amaç

Bu Kalite Yönetim Sistemi (KYS), Türkiye'deki sağlık mevzuatını ISO 9001:2015 kalite yönetim sistemi prensiplerine uygun olarak yönetmek için tasarlanmıştır.

### 1.1 Kapsam

Sistem aşağıdaki belge tiplerini kapsar:
- **Kanunlar**: TBMM tarafından çıkarılan temel mevzuat
- **Yönetmelikler**: Bakanlıklar tarafından çıkarılan düzenleyici işlemler
- **Genelgeler**: Genel uygulama esaslarını belirten yazılar
- **Tebliğler**: Belirli konularda açıklama yapan resmi yazılar
- **Kılavuzlar**: Uygulama standartları ve kılavuzlar

### 1.2 Amaç

- Sağlık mevzuatının merkezi ve güncel bir kaynağını oluşturmak
- Değişiklikleri otomatik olarak takip etmek
- Belgeler arası ilişkileri analiz etmek
- Uyumluluk ve kalite standartlarını sağlamak

---

## 2. Doküman Kontrolü

### 2.1 Doküman Tanımlama

Her belge aşağıdaki bilgilerle tanımlanır:

```json
{
  "document_name": "ayakta-teshis-tedavi",
  "document_type": "regulation",
  "official_name": "Ayakta Teşhis ve Tedavi Yapılan Özel Sağlık Kuruluşları Hakkında Yönetmelik",
  "resmi_gazete_no": "26797",
  "resmi_gazete_date": "2008-02-15"
}
```

- **Benzersiz Kimlik**: Klasör adı (örn: `ayakta-teshis-tedavi`)
- **Versiyon Numarası**: Tarih bazlı (YYYY-MM-DD)
- **Hash Değeri**: SHA-256 ile içerik doğrulama

### 2.2 Doküman Onaylama

#### Otomatik Onaylama
- Resmi Gazete'de yayınlanma tarihi otomatik onay sayılır
- mevzuat.gov.tr kaynağından alınan belgeler doğrulanmış kabul edilir

#### Manuel Ekleme
- İki bağımsız kişi tarafından doğrulama gereklidir
- Pull request review süreci ile yapılır
- Kaynak referansı zorunludur

### 2.3 Doküman Dağıtımı

- **GitHub Repository**: Public repository olarak tüm paydaşlara açık
- **Erişim**: HTTPS üzerinden clone/pull
- **Bildirim**: GitHub watch özelliği ile değişiklik bildirimleri

### 2.4 Doküman Güncelleme

Güncellemeler aşağıdaki durumlarda yapılır:
1. Resmi Gazete'de yeni yayın
2. Mevzuatta değişiklik
3. Hata düzeltme (typo, format vb.)

Her güncelleme için:
- Yeni versiyon oluşturulur
- Changelog güncellenir
- Git commit yapılır
- Otomatik testler çalıştırılır

---

## 3. Kayıtların Kontrolü

### 3.1 Kayıt Tanımlama

Tüm kayıtlar `metadata.json` dosyalarında saklanır:

```json
{
  "document_name": "ayakta-teshis-tedavi",
  "versions": [
    {
      "date": "2025-01-07",
      "hash": "a1b2c3...",
      "metadata": {
        "publication_date": "2025-01-07",
        "resmi_gazete": "32750"
      }
    }
  ],
  "current_version": "2025-01-07",
  "last_updated": "2025-01-07T10:30:00"
}
```

### 3.2 Kayıt Saklama

- **Minimum Saklama Süresi**: 10 yıl
- **Konum**: `versions/` dizini altında
- **Yedekleme**: Git repository ile otomatik
- **Erişim**: Tüm versiyonlar GitHub üzerinden erişilebilir

### 3.3 Kayıt İmhası

Kayıt imhası sadece aşağıdaki durumlarda yapılır:
- Duplicate (çift) kayıtlar
- Hatalı yüklemeler
- Yasal zorunluluk (KVKK vb.)

**Süreç**:
1. İmha talebi oluşturulur (GitHub issue)
2. Yönetici onayı alınır
3. Git history'den kaldırılır
4. İmha kaydı tutulur

---

## 4. Değişiklik Yönetimi

### 4.1 Değişiklik Kaynakları

#### Otomatik
- Resmi Gazete günlük taraması
- mevzuat.gov.tr kontrolü
- Bakanlık web siteleri

#### Manuel
- Pull request
- Issue bildirimi
- Kullanıcı geri bildirimi

### 4.2 Değişiklik Değerlendirmesi

Her değişiklik için:

1. **Otomatik Diff Analizi**
   - Satır bazında karşılaştırma
   - Madde değişikliklerini tespit
   - Ekleme/silme sayısı

2. **Etki Analizi**
   - İlişkili belgeleri tespit
   - Bağımlılık kontrolü
   - Uyarı oluşturma

### 4.3 Değişiklik Onayı

#### Otomatik Onay
- Resmi kaynaklardan gelen değişiklikler
- Hash doğrulaması geçenler

#### Manuel Onay
- Kullanıcı katkıları
- Büyük yapısal değişiklikler
- Code review süreci

### 4.4 Değişiklik Uygulaması

```bash
# 1. Versiyon oluştur
python scripts/main.py --daily-update

# 2. Git commit
git add .
git commit -m "🤖 Günlük güncelleme: YYYY-MM-DD"

# 3. Changelog güncelle
# Otomatik olarak yapılır

# 4. Push
git push origin main
```

---

## 5. İç Denetim

### 5.1 Denetim Programı

| Frekans | Kapsam | Sorumlu |
|---------|--------|---------|
| Günlük | Yeni yayınlar | GitHub Actions |
| Haftalık | Uyumluluk kontrolü | GitHub Actions |
| Aylık | Tam sistem denetimi | Sistem Yöneticisi |
| Yıllık | ISO 9001 uyumluluk | Dış Denetçi |

### 5.2 Denetim Kriterleri

1. **Belge Eksiksizliği**
   - `current.md` dosyası mevcut mu?
   - `metadata.json` geçerli mi?
   - `versions/` dizini var mı?

2. **Metadata Geçerliliği**
   - Zorunlu alanlar dolu mu?
   - JSON formatı geçerli mi?
   - Tarihler tutarlı mı?

3. **Versiyon Güncelliği**
   - Son güncelleme < 90 gün önce mi?
   - En az 1 versiyon var mı?

4. **İlişki Tutarlılığı**
   - Referanslar geçerli mi?
   - Döngüsel bağımlılık yok mu?

### 5.3 Denetim Raporlama

Raporlar otomatik oluşturulur:

```bash
python scripts/main.py --check-compliance
```

Çıktı: `data/compliance-report.md`

---

## 6. Düzeltici ve Önleyici Faaliyetler

### 6.1 Problem Tanımlama

Problemler şu yollarla tespit edilir:
- Otomatik compliance check raporları
- GitHub Issues
- Kullanıcı bildirimleri
- Denetim bulguları

### 6.2 Kök Neden Analizi

Her problem için:
1. Tekrar eden mi? (log analizi)
2. Sistemik mi yoksa izole mi?
3. Otomatikleştirme ile önlenebilir mi?

### 6.3 Düzeltici Faaliyet

```mermaid
graph LR
    A[Problem Tespit] --> B[Kök Neden Analizi]
    B --> C[Çözüm Tasarımı]
    C --> D[Uygulama]
    D --> E[Doğrulama]
    E --> F[Dokümantasyon]
```

### 6.4 Önleyici Faaliyet

- **Otomasyon Artırma**: Manuel süreçleri otomatikleştir
- **Veri Validasyonu**: Input kontrollerini güçlendir
- **Test Coverage**: Otomatik test sayısını artır
- **Dökümantasyon**: Prosedürleri netleştir

---

## 7. Sürekli İyileştirme

### 7.1 Performans Metrikleri

```yaml
metrics:
  guncellik_orani:
    hedef: "> 95%"
    hesaplama: "Güncel belgeler / Toplam belgeler"

  uyumluluk_skoru:
    hedef: "100%"
    hesaplama: "Sorunsuz belgeler / Toplam belgeler"

  kapsam_orani:
    hedef: "> 90%"
    hesaplama: "Sistemdeki belgeler / Tüm sağlık mevzuatı"

  yanit_suresi:
    hedef: "< 24 saat"
    hesaplama: "RG yayını - Sisteme ekleme arası süre"
```

### 7.2 İyileştirme Döngüsü

**PDCA (Plan-Do-Check-Act) Döngüsü:**

1. **Plan**: Quarterly planning meetings
2. **Do**: Geliştirme ve implementasyon
3. **Check**: Metrik analizi ve denetim
4. **Act**: İyileştirmeleri uygula

### 7.3 Paydaş Geri Bildirimi

- GitHub Discussions
- Issue tracker
- User surveys (6 ayda bir)
- Community contributions

---

## 8. Sorumluluklar

### 8.1 Sistem Yöneticisi

- Günlük otomasyonları izleme
- Hata giderme
- Kullanıcı desteği
- Aylık denetim

### 8.2 Geliştiriciler

- Kod geliştirme
- Bug fix
- Yeni özellik ekleme
- Code review

### 8.3 Kalite Sorumlusu

- Uyumluluk kontrolü
- Denetim planlaması
- İyileştirme önerileri
- Dokümantasyon

---

## 9. Referanslar

- ISO 9001:2015 - Kalite Yönetim Sistemleri
- ISO/IEC 27001 - Bilgi Güvenliği
- Resmi Gazete: https://www.resmigazete.gov.tr
- Mevzuat Bilgi Sistemi: https://www.mevzuat.gov.tr

---

**Doküman Sahibi**: Sistem Yöneticisi
**Onaylayan**: Kalite Sorumlusu
**Gözden Geçirme Tarihi**: Yıllık
