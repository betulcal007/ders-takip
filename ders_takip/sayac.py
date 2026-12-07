import time


def geri_sayim_baslat(dakika, ders_adi):
    toplam_saniye = dakika * 60
    print(f"\n{ders_adi} için {dakika} dakikalık sayaç başladı. (Durdurmak için Ctrl+C)")

    try:
        while toplam_saniye > 0:
            dk, sn = divmod(toplam_saniye, 60)
            print(f"\rKalan süre: {dk:02d}:{sn:02d}", end="", flush=True)
            time.sleep(1)
            toplam_saniye -= 1

        print(f"\n{ders_adi} çalışması bitti, eline sağlık!")
        return True

    except KeyboardInterrupt:
        print("\nSayaç iptal edildi, kayıt eklenmedi.")
        return False
