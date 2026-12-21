# Yem Entegrasyon Sistemi: Tedarik Zinciri ve Akıllı Karar Desteği

Sistemin hedeflediği canlı kullanım senaryosunda yerel yem bayilerinin satış, depo stok hareketi ve tedarik süreçlerini PostgreSQL tabanlı tek bir ilişkisel veri akışında birleştirerek haftalık talep tahmini (AS1) ve insan denetimli sipariş önerisi (AS2) sunan modüler bir karar destek sistemidir. 

Mevcut prototip ve deneysel doğrulama aşamasında çalışma **üç aşamalı veri stratejisi** üzerine kuruludur:
1. **AS1 (Model Doğrulaması):** M5 açık kaynak veri setinin aralıklı talep alt kümesi üzerinde talep tahmini model karşılaştırmaları.
2. **AS2 (Stok ve Sipariş Simülasyonu):** Pilot bayiden alınan saha parametrelerine dayalı 104 haftalık sentetik veri simülasyonu ve duyarlılık analizleri.
3. **İleriye Dönük Saha Takibi:** Aralık 2026 itibarıyla bayide başlatılması planlanan haftalık satış, gelen ürün ve stok kayıtlarının toplanması.

LightGBM, Prophet ve aralıklı talep modelleriyle (Croston/SBA/TSB) desteklenen bu altyapı, n8n iş akışı otomasyonu ve Streamlit arayüzü üzerinden yerel işletmelerin stok tükenmesi ve atıl stok maliyetlerini en aza indirmeyi hedefler.

## Klasör Yapısı
*Mevcut Dosyalar:*
- `data/ornek_veri.csv` : Veri alanlarını göstermek için hazırlanmış **varsayımsal örnek kayıt kesiti** *(gerçek bir satış kaydı değildir; rapordaki Tablo 4 ile uyumludur)*.
- `data/parametre_tablosu.csv` : Pilot bayiden alınan saha parametreleri tablosu *(rapordaki Tablo 2 ile uyumludur)*.
- `data/haftalik_kayit.csv` : Bayiden alınan ileriye dönük haftalık saha kayıtları *(19.12.2026 tarihli 1. hafta kaydı eklendi)*.
- `veri_sozlugu.md` : Sistemde kullanılan tabloların, alan adlarının, veri tiplerinin ve iş kurallarının tanımları.
- `src/sentetik_veri_uretici.py` : Sentetik veri üretimi için iskelet betik *(geliştirme aşamasında)*.

*Planlanan Dosyalar:*
- `data/sentetik_veri_v1.csv` : Saha parametre tablosuna göre üretilecek 104 haftalık sentetik veri seti.
- `src/` : M5 veri seçimi, talep tahmini modelleri (AS1) ve stok simülasyonu (AS2) betikleri.

## Teknoloji Yığını

- **Veritabanı:** PostgreSQL
- **Analitik & Modelleme:** Python, Pandas, LightGBM, Prophet
- **Otomasyon & Arayüz:** n8n, Streamlit, Docker
