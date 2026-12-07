from kayit_islemleri import kayitlari_getir, ozet_hesapla, yeni_kayit_ekle
from sayac import geri_sayim_baslat


def menu_goster():
    print("\n--- DERS ÇALIŞMA TAKİP ---")
    print("1 - Pomodoro başlat (25 dk)")
    print("2 - Süreyi kendim belirleyeyim")
    print("3 - Çalışma istatistiklerim")
    print("4 - Son kayıtları gör")
    print("5 - Çıkış")


def calistir():
    while True:
        menu_goster()
        secim = input("Seçimin: ").strip()

        if secim == "1":
            ders = input("Hangi derse çalışacaksın?: ").strip()
            if not ders:
                ders = "Genel Tekrar"

            if geri_sayim_baslat(25, ders):
                yeni_kayit_ekle(ders, 25)
                print("Kayıt eklendi.")

        elif secim == "2":
            ders = input("Hangi derse çalışacaksın?: ").strip()
            if not ders:
                ders = "Genel Tekrar"

            try:
                sure = int(input("Kaç dakika çalışacaksın?: ").strip())
                if sure <= 0:
                    print("Süre 0'dan büyük olmalı.")
                    continue
            except ValueError:
                print("Lütfen sadece sayı gir.")
                continue

            if geri_sayim_baslat(sure, ders):
                yeni_kayit_ekle(ders, sure)
                print("Kayıt eklendi.")

        elif secim == "3":
            seans_sayisi, bugun, toplam = ozet_hesapla()
            print(f"\nBugün çalışılan: {bugun} dk")
            print(f"Toplam çalışılan: {toplam} dk")
            print(f"Tamamlanan oturum: {seans_sayisi}")

        elif secim == "4":
            kayitlar = kayitlari_getir()
            if len(kayitlar) == 0:
                print("\nHenüz hiç kayıt yok.")
            else:
                print("\n--- Son Çalışmalar ---")
                for k in kayitlar[-5:]:
                    print(f"* {k['tarih']} -> {k['ders']} ({k['sure']} dk)")

        elif secim == "5":
            print("Program kapatılıyor...")
            break

        else:
            print("Hatalı seçim yaptın, 1-5 arası bir sayı gir.")


if __name__ == "__main__":
    calistir()
