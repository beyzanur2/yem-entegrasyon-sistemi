# Yem Entegrasyon Sistemi: Tedarik Zinciri ve Akıllı Karar Desteği

Yerel yem bayilerinin satış, depo stok hareketi ve tedarik süreçlerini PostgreSQL tabanlı tek bir ilişkisel veri akışında birleştirerek haftalık talep tahmini (AS1) ve insan denetimli sipariş önerisi (AS2) sunan modüler bir karar destek sistemidir. LightGBM, Prophet ve aralıklı talep modelleriyle (Croston/SBA/TSB) desteklenen bu altyapı, n8n iş akışı otomasyonu ve Streamlit arayüzü üzerinden yerel işletmelerin stok tükenmesi ve atıl stok maliyetlerini en aza indirmeyi hedefler.

## Klasör Yapısı

* `data/` : Saha parametrelerine dayalı 104 haftalık anonimleştirilmiş sentetik veri seti ve örnek veri kesiti (Kişisel/müşteri verisi içermez).
* `veri_sozlugu.md` : Sistemde kullanılan tabloların, alan adlarının, veri tiplerinin ve iş kurallarının tanımları.
* `src/` : Veri ön işleme, talep tahmini modelleri (AS1) ve stok simülasyonu (AS2) kaynak kodları *(Geliştirme aşamasında)*.

## Teknoloji Yığını

* **Veritabanı:** PostgreSQL
* **Analitik & Modelleme:** Python, Pandas, LightGBM, Prophet
* **Otomasyon & Arayüz:** n8n, Streamlit, Docker
