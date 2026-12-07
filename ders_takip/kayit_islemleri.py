import json
import os
from datetime import datetime

DOSYA_ADI = "calisma_kayitlari.json"


def kayitlari_getir():
    if not os.path.exists(DOSYA_ADI):
        return []
    with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
        return json.load(dosya)


def yeni_kayit_ekle(ders_adi, dakika):
    kayitlar = kayitlari_getir()
    tarih_saat = datetime.now().strftime("%d.%m.%Y %H:%M")

    yeni_veri = {
        "ders": ders_adi,
        "sure": dakika,
        "tarih": tarih_saat
    }

    kayitlar.append(yeni_veri)
    with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
        json.dump(kayitlar, dosya, ensure_ascii=False, indent=4)


def ozet_hesapla():
    kayitlar = kayitlari_getir()
    bugun = datetime.now().strftime("%d.%m.%Y")

    bugunku_sure = 0
    toplam_sure = 0

    for k in kayitlar:
        toplam_sure += k["sure"]
        if k["tarih"].startswith(bugun):
            bugunku_sure += k["sure"]

    return len(kayitlar), bugunku_sure, toplam_sure
