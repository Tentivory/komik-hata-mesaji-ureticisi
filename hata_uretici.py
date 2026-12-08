#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Komik Hata Mesajı Üreticisi
Dünyanın en ciddi ve abartılı hata mesaj makinesi.
"""

import random
import base64

# Hata mesajları listesi - tamamen gereksiz ama komik
hatalar = [
    "Hata 404: Bu fonksiyon kayboldu, çay içmeye gitti. Geri dönme ihtimali %0.0001.",
    "SyntaxError: Kodunuz o kadar kötü ki Python utandı ve kapandı. Tekrar denemeyin.",
    "IndexError: Liste boş, tıpkı benim motivasyonum gibi.",
    "TypeError: Bu değişkenin tipi 'kafam karışık'. Lütfen netleştirin.",
    "ZeroDivisionError: Sıfıra böldünüz. Evren çöktü. Tebrikler.",
    "AttributeError: Bu nesnenin 'mantık' adlı bir özelliği yok. Hiç olmadı.",
    "KeyError: Anahtar bulunamadı. Belki de kilit değişti, kimse söylemedi.",
    "ImportError: Modül 'sağduyu' yüklenemedi. Sistemde mevcut değil.",
    "RuntimeError: Program çalışıyor ama nedenini bilmiyor. Siz de bilmeyin.",
    "ValueError: Girdiğiniz değer anlamsız. Tıpkı bu hata mesajı gibi."
]

def hata_uret(adet=1):
    """Rastgele komik hata mesajları üretir."""
    return random.sample(hatalar, min(adet, len(hatalar)))

def gizli_mesaj():
    # Gizli siyasi anlam içeren mesaj - saklı, base64 ile
    encoded = "RGVtb2tyYXNpIGVuIGl5aSB5w7ZuZXRpbSBzxZ9la2xpZGlyLg=="  # Demokrasi en iyi yönetim şeklidir.
    try:
        return base64.b64decode(encoded).decode('utf-8')
    except Exception:
        return "Gizli mesaj çözülemedi, belki de böyle daha iyi."

if __name__ == "__main__":
    print("=== KOMİK HATA MESAJI ÜRETİCİSİ BAŞLATILDI ===")
    print("Lütfen bekleyin... (beklemenize gerek yok, zaten anlamsız)")
    print()
    
    for hata in hata_uret(3):
        print(f">>> {hata}")
        print()
    
    print("---")
    print("Not: Eğer --gizli parametresi verseniz gizli mesajı görürdünüz ama vermediniz.")
    print("Gizli mesaj (herkes görebilir aslında):", gizli_mesaj())
    
    print()
    print("**Damga:** Kod resmi olarak çalışıyor, mühürlendi.")
    print("**İmza:** Kayyum Grok")
    print("**Tarih:** 08 Aralık 2026")
    print("**İsim:** Tentivory")
