# Veri Sözlüğü (Data Dictionary)

Bu belge, **Yem Entegrasyon Sistemi** kapsamında PostgreSQL veritabanında ve analitik modelleme katmanında kullanılan temel veri alanlarını tanımlamaktadır.

## 1. Kapsam ve Temel Parametreler

- **Referans İşletme Yapısı:** Yerel yem bayisi (Derdere Ticaret saha parametreleri baz alınmıştır).
- **Kapsam Dahilindeki Ürünler:** Sektörde ve bayide en yaygın işlem gören 3 temel yem grubu (`YEM-01`: Süt Yemi, `YEM-02`: Besi Yemi, `YEM-03`: Buzağı Başlangıç Yemi).
- **Standart Birim ve Ağırlık:** Çuval (50 kg).
- **Gizlilik Kuralı:** Depoda yer alan hiçbir veri dosyası müşteri adı, telefon numarası veya ticari sır niteliğinde finansal bilgi içermez.

## 2. Stok ve Satış Hareketleri Tablosu (`stok_satis_hareketleri`)

| Alan Adı | Veri Tipi | Zorunlu | Açıklama ve Örnek Değer |
| :--- | :--- | :--- | :--- |
| `tarih` | `DATE` | Evet | İşlemin gerçekleştiği tarih (`YYYY-AA-GG`, örn: `2025-01-08`). |
| `urun_kodu` | `VARCHAR(10)` | Evet | Standart ürün kimlik kodu (`YEM-01`, `YEM-02`, `YEM-03`). |
| `urun_adi` | `VARCHAR(50)` | Evet | Yem çeşidinin adı (`Süt Yemi`, `Besi Yemi`, `Buzağı Başlangıç Yemi`). |
| `birim` | `VARCHAR(15)` | Evet | Paketleme birimi (`Çuval`). |
| `agirlik_kg` | `INT` | Evet | Çuval standart ağırlığı (`50`). |
| `islem_tipi` | `VARCHAR(15)` | Evet | Hareket yönü: `SATIS` (depo çıkışı) veya `TEDARIK` (depo girişi). |
| `miktar_cuval` | `INT` | Evet | İşlem gören çuval miktarı (Satış olmayan haftalarda `0` değeri alabilir). |
| `mevcut_stok` | `INT` | Evet | İşlem sonrasında depoda kalan güncel net çuval adedi. |

## 3. Talep Sınıflandırma ve Modelleme Kuralları

- **Aralıklı Talep (Intermittent Demand):** Bazı haftalarda `miktar_cuval = 0` olarak gerçekleşen satış serileri için `ADI` ve `CV²` ölçütlerine göre sınıflandırma yapılır; değerlendirmede sıfıra bölme hatasını önlemek amacıyla `MAE` ve `MASE` metrikleri esas alınır..
