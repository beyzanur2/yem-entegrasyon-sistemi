# Yem Entegrasyon Sistemi - Sentetik Veri Üretici Betik (AS2 Simülasyonu)
# Saha parametrelerine dayalı 104 haftalık sentetik talep ve stok serisi üretimi için iskelet dosya.
# Durum: İskelet aşamasında; parametre tablosu ve üretim kodu sonraki adımda eklenecektir.
import os
import numpy as np
import pandas as pd

# Tekrarlanabilirlik için sabit tohum (seed)
np.random.seed(42)

# Saha parametreleri (Derdere Ticaret - Tablo 2 / parametre_tablosu.csv)
HAFTA_SAYISI = 104
BASLANGIC_TARIHI = "2024-12-23"  # 2 yıllık geriye dönük haftalık seri

URUNLER = [
    {"kod": "YEM-01", "ad": "Süt Yemi", "pay": 0.50},
    {"kod": "YEM-02", "ad": "Besi Yemi", "pay": 0.25},
    {"kod": "YEM-03", "ad": "Buzağı Başlangıç Yemi", "pay": 0.25},
]

# Kış aylık 1.000 çuval (~230,8/hafta), yaz aylık 800 çuval (~184,6/hafta)
KIS_HAFTALIK = 1000 / 4.33
YAZ_HAFTALIK = 800 / 4.33

# Aralıklı talep (0 satış) olasılığı - yerel bayi simülasyonu için gerçekçi oranlar
SIFIR_SATIS_OLASILIGI = {
    "YEM-01": 0.05,  # Süt yemi daha düzenli
    "YEM-02": 0.15,  # Besi yemi daha dalgalı
    "YEM-03": 0.25,  # Buzağı yemi en aralıklı talep
}

tarihler = pd.date_range(start=BASLANGIC_TARIHI, periods=HAFTA_SAYISI, freq="W-SAT")
kayitlar = []

# Başlangıç stokları (yaklaşık 1 aylık pay kadar başlangıç devri)
stoklar = {
    "YEM-01": 400,
    "YEM-02": 200,
    "YEM-03": 200,
}

for hafta_no, tarih in enumerate(tarihler, start=1):
    ay = tarih.month
    # Mevsimsellik: Kış (Kasım-Mart), Yaz (Mayıs-Eylül), Geçiş (Nisan, Ekim)
    if ay in [11, 12, 1, 2, 3]:
        toplam_beklenen_satis = KIS_HAFTALIK
    elif ay in [5, 6, 7, 8, 9]:
        toplam_beklenen_satis = YAZ_HAFTALIK
    else:
        toplam_beklenen_satis = (KIS_HAFTALIK + YAZ_HAFTALIK) / 2

    # Ayda 2 defa sipariş (her 2 haftada bir depo girişi simülasyonu)
    siparis_haftasi = (hafta_no % 2 == 1)

    for urun in URUNLER:
        kod = urun["kod"]
        ad = urun["ad"]
        pay = urun["pay"]

        # 1. Tedarik (Depo Girişi) - Sipariş haftalarında 2 haftalık ihtiyacı tamamla
        if siparis_haftasi:
            tedarik_suresi_gun = int(np.random.randint(3, 8))  # 3-7 gün arası
            gelen_cuval = int(round((toplam_beklenen_satis * 2) * pay))
        else:
            tedarik_suresi_gun = 0
            gelen_cuval = 0

        # 2. Satış (Talep) - Aralıklı talep + rastgele dalgalanma
        if np.random.rand() < SIFIR_SATIS_OLASILIGI[kod]:
            satilan_cuval = 0
        else:
            ortalama = toplam_beklenen_satis * pay
            # Hafif oynaklık (Poisson benzeri doğal dağılım)
            satilan_cuval = int(np.random.normal(loc=ortalama, scale=ortalama * 0.20))
            satilan_cuval = max(0, satilan_cuval)

        # Stoktan fazla satış yapılamaz
        mevcut_miktar = stoklar[kod] + gelen_cuval
        satilan_cuval = min(satilan_cuval, mevcut_miktar)
        kapanis_stoku = mevcut_miktar - satilan_cuval
        stoklar[kod] = kapanis_stoku

        kayitlar.append({
            "hafta": hafta_no,
            "tarih": tarih.strftime("%Y-%m-%d"),
            "urun_kodu": kod,
            "urun_adi": ad,
            "birim": "Çuval",
            "agirlik_kg": 50,
            "satilan_cuval": satilan_cuval,
            "gelen_cuval": gelen_cuval,
            "tedarik_suresi_gun": tedarik_suresi_gun,
            "hafta_sonu_stok": kapanis_stoku,
        })

df = pd.DataFrame(kayitlar)

# data klasörü yoksa oluştur ve CSV olarak kaydet
os.makedirs("data", exist_ok=True)
cikti_yolu = os.path.join("data", "sentetik_veri_v1.csv")
df.to_csv(cikti_yolu, index=False, encoding="utf-8-sig")

print(f"Başarıyla üretildi: {cikti_yolu}")
print(f"Toplam satır sayısı: {len(df)} (104 hafta x 3 ürün)")
print("\nİlk 6 satır:")
print(df.head(6).to_string(index=False))
