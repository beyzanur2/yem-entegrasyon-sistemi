# Yem Entegrasyon Sistemi: Tedarik Zinciri ve Akıllı Karar Desteği
# Yem Entegrasyon Sistemi: Tedarik Zinciri ve Akıllı Karar Desteği

Sistemin hedeflediği canlı kullanım senaryosunda yerel yem bayilerinin satış, depo stok hareketi ve tedarik süreçlerini PostgreSQL tabanlı tek bir ilişkisel veri akışında birleştirerek haftalık talep tahmini (AS1) ve insan denetimli sipariş önerisi (AS2) sunan modüler bir karar destek sistemidir. Mevcut prototip ve deneysel doğrulama aşamasında çalışma üç aşamalı veri stratejisi üzerine kuruludur: (1) M5 açık kaynak veri seti üzerinde talep tahmini model karşılaştırmaları (AS1), (2) pilot bayiden alınan saha parametrelerine dayalı 104 haftalık sentetik stok ve sipariş simülasyonu (AS2) ve (3) Aralık 2026 itibarıyla bayide başlatılan ileriye dönük haftalık saha takibi. LightGBM, Prophet ve aralıklı talep modelleriyle (Croston/SBA/TSB) desteklenen bu altyapı, n8n iş akışı otomasyonu ve Streamlit arayüzü üzerinden yerel işletmelerin stok tükenmesi ve atıl stok maliyetlerini en aza indirmeyi hedefler.

## Klasör Yapısı

- `veri/` : Saha parametrelerine dayalı örnek veri kesiti ve sentetik veri seti dosyaları (Kişisel/müşteri verisi içermez).
- `veri_sozlugu.md` : Sistemde kullanılan tabloların, alan adlarının, veri tiplerinin ve iş kurallarının tanımları.
- `src/` : Sentetik veri üretici iskelet betiği (`sentetik_veri_uretici.py`), talep tahmini modelleri (AS1) ve stok simülasyonu (AS2) kaynak kodları *(Geliştirme aşamasında)*.

## Teknoloji Yığını

- **Veritabanı:** PostgreSQL
- **Analitik & Modelleme:** Python, Pandas, LightGBM, Prophet
- **Otomasyon & Arayüz:** n8n, Streamlit, Docker

Yerel yem bayilerinin satış, depo stok hareketi ve tedarik süreçlerini PostgreSQL tabanlı tek bir ilişkisel veri akışında birleştirerek haftalık talep tahmini (AS1) ve insan denetimli sipariş önerisi (AS2) sunan modüler bir karar destek sistemidir. LightGBM, Prophet ve aralıklı talep modelleriyle (Croston/SBA/TSB) desteklenen bu altyapı, n8n iş akışı otomasyonu ve Streamlit arayüzü üzerinden yerel işletmelerin stok tükenmesi ve atıl stok maliyetlerini en aza indirmeyi hedefler.

## Klasör Yapısı

* `data/` : Saha parametrelerine dayalı 104 haftalık anonimleştirilmiş sentetik veri seti ve örnek veri kesiti (Kişisel/müşteri verisi içermez).
* `veri_sozlugu.md` : Sistemde kullanılan tabloların, alan adlarının, veri tiplerinin ve iş kurallarının tanımları.
* `src/` : Veri ön işleme, talep tahmini modelleri (AS1) ve stok simülasyonu (AS2) kaynak kodları *(Geliştirme aşamasında)*.

## Teknoloji Yığını

* **Veritabanı:** PostgreSQL
* **Analitik & Modelleme:** Python, Pandas, LightGBM, Prophet
* **Otomasyon & Arayüz:** n8n, Streamlit, Docker
