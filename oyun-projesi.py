
# ============================================================
#                 PROJECT DIAGRAMS (ASCII UML)
# ============================================================

# ------------------------------------------------------------
# USE-CASE DIAGRAM
# ------------------------------------------------------------
#
#                +-------------+
#                |   Oyuncu    |
#                +-------------+
#                       |
#      -----------------------------------------
#      |                  |                    |
#  Harf Tahmini      İşlem Çözme           İpucu Alma
#      \                  |                    /
#       \                 |                   /
#                +------------------+
#                |   Oyunu Oyna    |
#                +------------------+
#
# ------------------------------------------------------------


# ------------------------------------------------------------
# ACTIVITY DIAGRAM
# ------------------------------------------------------------
#
#           +------------------+
#           |   Oyun Başlar    |
#           +------------------+
#                     |
#                Kelime seç
#                     |
#               Tur başlatılır
#                     |
#      +-------------------------------+
#      | 1) Harf Tahmini               |
#      | 2) İşlem Çözme                |
#      | 3) İpucu Alma                 |
#      +-------------------------------+
#                     |
#        Kelime bulundu mu?
#             /           \
#           evet          hayır
#            |              |
#      +-------------+   Hata hakkı bitti mi?
#      | Kazanıldı   |      /        \
#      +-------------+    evet       hayır
#                          |           |
#                     +-----------+   Yeni tur
#                     | Kaybedildi|
#                     +-----------+
#
# ------------------------------------------------------------


# ------------------------------------------------------------
# FLOWCHART (GENEL AKIŞ)
# ------------------------------------------------------------
#
#   [Başla]
#      |
#   Kelime seç --> Değişkenleri sıfırla
#      |
#   Döngü Başla
#      |
#   (Harf / İşlem / İpucu / Çıkış)
#      |
#   Eğer Harf:
#         Doğru mu? → Evet: +10 puan
#                       Hayır: hata +1
#   Eğer İşlem:
#         Doğru mu? → Bonus + harf aç
#                       Hayır: hata +1
#   Eğer İpucu:
#         Bonus varsa kategori göster
#   Eğer Çıkış:
#         Oyunu bitir
#
#   Kazandı mı? → Evet → Bitir
#   Kaybetti mi? → Evet → Bitir
#
#   Döngüye geri dön
#
# ------------------------------------------------------------
# ============================================================


import random, json, os


def kelime_sec():
    k = {"Meyveler": ["ELMA", "MUZ", "KIVI"], "Hayvanlar": ["KEDI", "KUS", "ASLAN"], "Teknoloji": ["KLAVYE", "YAZILIM"]}
    kat = random.choice(list(k.keys()))
    return kat, random.choice(k[kat])


def asmaca(h):
    sahne = [
        "  +---+\n  |   |\n      |\n",
        "  +---+\n  |   |\n  O   |\n",
        "  +---+\n  |   |\n  O   |\n  |   |\n",
        "  +---+\n  |   |\n  O   |\n /|   |\n",
        "  +---+\n  |   |\n  O   |\n /|\\  |\n",
        "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n",
        "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n"
    ]
    print(sahne[min(h, 6)])


def skor_kaydet(isim, skor):
    yol = "scores.json"
    try:
        data = json.load(open(yol, "r", encoding="utf-8"))
    except:
        data = []
    data.append({"isim": isim, "skor": skor})
    data = sorted(data, key=lambda x: x["skor"], reverse=True)[:5]
    json.dump(data, open(yol, "w", encoding="utf-8"), indent=2, ensure_ascii=False)


def islem(secimler):
    tum = ["+", "-", "*", "/"]
    kalan = [i for i in tum if i not in secimler]
    if not kalan:
        print("İşlem kalmadı.");
        return None
    print("İşlemler:", kalan)
    sec = input("Seç: ")
    return sec if sec in kalan else None


def islem_coz(islem):
    try:
        a = float(input("1: "))
        b = float(input("2: "))
    except:
        return False

    if islem == "/" and b == 0:
        return "hata"

    ger = {"+": a + b, "-": a - b, "*": a * b, "/": a / b}[islem]

    try:
        gir = float(input("Sonuç: "))
    except:
        return False

    return abs(gir - ger) < 1e-6


def oyun():
    kategori, kelime = kelime_sec()
    dogru, yanlis, kullanilan = set(), set(), set()
    hata, bonus, skor = 0, 0, 0

    print("\n=== KISA Calc & Hang ===")
    print("Kategori:", kategori)

    while True:
        asmaca(hata)
        print("Kelime:", " ".join([h if h in dogru else "_" for h in kelime]))
        print("Tahmin:", " ".join(sorted(dogru | yanlis)))
        print(f"Hata:{6 - hata}  Bonus:{bonus}  Skor:{skor}\n")

        if all(h in dogru for h in kelime):
            skor += 50;
            print("Kazandınız! Kelime:", kelime);
            break
        if hata >= 6:
            skor -= 20;
            print("Kaybettiniz! Kelime:", kelime);
            break

        print("1) Harf  2) İşlem  3) İpucu  4) Çıkış")
        sec = input("Seçim: ")

        if sec == "1":
            h = input("Harf: ").upper()
            if len(h) != 1 or not h.isalpha(): print("Tek harf!"); continue
            if h in dogru or h in yanlis: print("Zaten denendi."); continue
            if h in kelime:
                dogru.add(h); skor += 10
            else:
                yanlis.add(h); hata += 1; skor -= 5


        elif sec == "2":
            s = islem(kullanilan)
            if not s: continue
            kullanilan.add(s)
            r = islem_coz(s)

            if r == "hata":
                print("0'a bölünmez."); hata += 1; skor -= 10
            elif r:
                print("Doğru işlem! +1 bonus"); bonus += 1; skor += 15;
            else:
                print("Yanlış işlem!"); hata += 1; skor -= 10


        elif sec == "3":
            if bonus > 0:
                bonus -= 1; print("İpucu:", kategori)
            else:
                print("Bonus yok.")

        elif sec == "4":
            print("Çıkış yapıldı.");
            break
        else:
            print("Geçersiz!")

    isim = input("Skor kaydı için isim: ")
    if isim:
        skor_kaydet(isim, skor)
        print("Skor kaydedildi.")


oyun()