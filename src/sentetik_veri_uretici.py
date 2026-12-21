# Yem Entegrasyon Sistemi - Sentetik Veri Üretici Betik (AS2 Simülasyonu)
# Saha parametrelerine dayalı 104 haftalık sentetik talep ve stok serisi üretimi için iskelet dosya.
# Durum: İskelet aşamasında; parametre tablosu ve üretim kodu sonraki adımda eklenecektir.
import csv
import os
import random
from datetime import datetime, timedelta

# Tekrarlanabilirlik için sabit tohum (seed)
random.seed(42)

# Saha parametreleri (Derdere Ticaret - Tablo 2 / parametre_tablosu.csv)
HAFTA_SAYISI = 104
BASLANGIC_TARIHI = datetime(2024, 12, 23)

URUNLER = [
    {"kod": "YEM-01", "ad": "Süt Yemi", "pay": 0.50},
    {"kod": "YEM-02", "ad": "Besi Yemi", "pay": 0.25},
    {"kod": "YEM-03", "ad": "Buzağı Başlangıç Yemi", "pay": 0.25},
]

# Kış aylık 1.000 çuval (~230,8/hafta), yaz aylık 800 çuval (~184,6/hafta)
KIS_HAFTALIK = 1000 / 4.33
YAZ_HAFTALIK = 800 / 4.33

SIFIR_SATIS_OLASILIGI = {
    "YEM-01": 0.05,  # Süt yemi daha düzenli
    "YEM-02": 0.15,  # Besi yemi daha dalgalı
    "YEM-03": 0.25,  # Buzağı yemi en aralıklı talep
}

stoklar = {
    "YEM-01": 400,
    "YEM-02": 200,
    "YEM-03": 200,
}

# İlk Cumartesi tarihine hizala
gun_farki = (5 - BASLANGIC_TARIHI.weekday()) % 7
ilk_cumartesi = BASLANGIC_TARIHI + timedelta(days=gun_farki)

kayitlar = []

for hafta_no in range(1, HAFTA_SAYISI + 1):
    tarih = ilk_cumartesi + timedelta(weeks=hafta_no - 1)
    ay = tarih.month

    if ay in (11, 12, 1, 2, 3):
        toplam_beklenen_satis = KIS_HAFTALIK
    elif ay in (5, 6, 7, 8, 9):
        toplam_beklenen_satis = YAZ_HAFTALIK
    else:
        toplam_beklenen_satis = (KIS_HAFTALIK + YAZ_HAFTALIK) / 2

    siparis_haftasi = (hafta_no % 2 == 1)

    for urun in URUNLER:
        kod = urun["kod"]
        ad = urun["ad"]
        pay = urun["pay"]

        if siparis_haftasi:
            tedarik_suresi_gun = random.randint(3, 7)
            gelen_cuval = int(round((toplam_beklenen_satis * 2) * pay))
        else:
            tedarik_suresi_gun = 0
            gelen_cuval = 0

        if random.random() < SIFIR_SATIS_OLASILIGI[kod]:
            satilan_cuval = 0
        else:
            ortalama = toplam_beklenen_satis * pay
            satilan_cuval = int(random.gauss(ortalama, ortalama * 0.20))
            satilan_cuval = max(0, satilan_cuval)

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

os.makedirs("data", exist_ok=True)
cikti_yolu = os.path.join("data", "sentetik_veri_v1.csv")

alan_adlari = [
    "hafta", "tarih", "urun_kodu", "urun_adi", "birim",
    "agirlik_kg", "satilan_cuval", "gelen_cuval",
    "tedarik_suresi_gun", "hafta_sonu_stok"
]

with open(cikti_yolu, mode="w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=alan_adlari)
    writer.writeheader()
    writer.writerows(kayitlar)

print(f"Başarıyla üretildi: {cikti_yolu}")
print(f"Toplam satır sayısı: {len(kayitlar)} (104 hafta x 3 ürün)")
print("\nİlk 6 satır:")
for satir in kayitlar[:6]:
    print(satir)
