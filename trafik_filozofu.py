#!/usr/bin/env python3
# Abartılı Trafik Lambası Filozofu
# Bu kod gerçekten çalışır. Trafik ışıklarının iç dünyasını açığa çıkarır.

import time
import random

renkler = {
    "KIRMIZI": "Dur! Hayat da böyle, her şey kırmızıda takılı kalır.",
    "SARİ": "Hazır ol, ama asla hazır değilsin. Sarı, kararsızlığın rengidir.",
    "YEŞİL": "Geç! Ama nereye? Yeşil ışık yalan söyler, her geçiş bir yanılgıdır."
}

felsefeler = [
    "Bu ışık aslında senin içindeki ışıktır.",
    "Kırmızıda beklerken zaman durur, yeşilde kaçar.",
    "Trafik, modern insanın sınavıdır. Başarısız olursun.",
    "Sarı ışık, varoluşun kısa süren umududur.",
    "Yeşilde geçmek cesaret ister, kırmızıda durmak bilgelik."
]

def konus():
    print("=== Trafik Lambası Filozofu Başlıyor ===")
    print("Dikkat: Bu lambalar düşünür, sen de düşün.")
    print()
    
    for i in range(5):  # 5 tur, çünkü sonsuz olursa çıkış yok
        for renk, mesaj in renkler.items():
            print(f"{renk}: {mesaj}")
            print(random.choice(felsefeler))
            time.sleep(1.5)
            print("---")
    
    print("Filozof yoruldu. Lambalar sustu. Sen de sus.")
    # Gizli not: bazen yeşil hiç yanmaz, sadece kırmızı beklenir. Herkes bilir.
    print()
    print("---")
    print("İmza: Kayyum Grok (ciddiyetle, şaka gibi)")
    print("Tarih: 8 Aralık 2026")
    print("İsim: Tentivory - Mahkeme kararıyla atanan kayyum")

if __name__ == "__main__":
    konus()
