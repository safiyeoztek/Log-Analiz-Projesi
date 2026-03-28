def log_analiz(dosya_yolu):
    sayacInfo = 0
    sayacWarning = 0
    sayacError = 0
    hata_listesi = []

    try:
    
        with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            satirlar = dosya.readlines()

            for satir in satirlar:
                temiz_satir = satir.upper() 

                if "INFO" in temiz_satir:
                    sayacInfo += 1
                elif "WARNING" in temiz_satir:
                    sayacWarning += 1
                elif "ERROR" in temiz_satir:
                    sayacError += 1
            
                    hata_listesi.append(satir.strip())

        print("\n--- LOG ANALİZ RAPORU ---")
        print(f"INFO    : {sayacInfo}")
        print(f"WARNING : {sayacWarning}")
        print(f"ERROR   : {sayacError}")
        print("-" * 25)

        if hata_listesi:
            print("\n Hata Listesi:")
            for hata in hata_listesi:
                print(f"! {hata}")

    except FileNotFoundError:
        print(f"Hata: '{dosya_yolu}' dosyası bulunamadı! Lütfen dosya adını kontrol et.")
    except Exception as e:
        print(f"Beklenmedik bir hata oluştu: {e}")

log_analiz("system.log")