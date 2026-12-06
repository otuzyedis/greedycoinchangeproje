# greedy_coin_change.py
# Ramazan Nergiz - Algoritma ve Programlama Temelleri Donem Projesi

def sirala_azalan(liste):
    """Listeyi buyukten kucuge siralar."""
    dizi = liste[:]
    n = len(dizi)
    for i in range(n):
        for j in range(0, n - i - 1):
            if dizi[j] < dizi[j + 1]:
                dizi[j], dizi[j + 1] = dizi[j + 1], dizi[j]
    return dizi


def greedy_coin_change(hedef_tutar, para_birimleri):
    if hedef_tutar < 0:
        return False, {}, 0, "Hedef tutar negatif olamaz."

    sirali_birimler = sirala_azalan(para_birimleri)
    kalan = hedef_tutar
    sayac_sozlugu = {}
    toplam_adet = 0

    for birim in sirali_birimler:
        if birim <= 0:
            continue
        adet = 0
        while kalan >= birim:
            kalan -= birim
            adet += 1
            toplam_adet += 1
        if adet > 0:
            sayac_sozlugu[birim] = adet

    if kalan == 0:
        return True, sayac_sozlugu, toplam_adet, "Basarili"
    else:
        return False, sayac_sozlugu, toplam_adet, f"Tam tutar olusturulamadi (Kalan: {kalan})."


def test_senaryolarini_calistir():
    testler = [
        ("Test 1 - Standart Tutar", 68, [1, 5, 10, 25, 50]),
        ("Test 2 - Buyuk Tutar", 143, [1, 5, 10, 25, 50]),
        ("Test 3 - Greedy Optimal Olmayan Durum", 6, [1, 3, 4]),
        ("Test 4 - Tam Karsilik Olmayan Durum", 6, [4, 3]),
    ]

    for ad, tutar, birimler in testler:
        basarili, dagilim, adet, durum = greedy_coin_change(tutar, birimler)
        print(f"=== {ad} | Hedef: {tutar}, Birimler: {birimler} ===")
        print(f"Durum: {durum} | Toplam Para Adedi: {adet} | Dagilim: {dagilim}\n")


if __name__ == "__main__":
    test_senaryolarini_calistir()
    try:
        girilen_tutar = int(input("Hedef tutari giriniz (tam sayi): "))
        girilen_birimler = [
            int(x.strip())
            for x in input("Para birimlerini virgul ile giriniz (orn. 1,5,10,25): ").split(",")
        ]
        basarili, dagilim, adet, durum = greedy_coin_change(
            girilen_tutar, girilen_birimler
        )
        print(f"\nSonuc -> Durum: {durum}, Toplam Adet: {adet}, Kullanilan Birimler: {dagilim}")
    except ValueError:
        print("Lutfen gecerli tam sayilar giriniz.")
