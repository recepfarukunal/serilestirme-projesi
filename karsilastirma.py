import json
import msgpack
import os

# 1. Örnek Veri Yapısı (Farklı veri tipleri: string, int, float, bool, list, dict)
ornek_veri = {
    "ogrenci_id": 20260101,
    "ad_soyad": "Ogrenci_Adi",
    "bolum": "Bilgisayar Muhendisligi",
    "aktif_mi": True,
    "gno": 3.42,
    "dersler": [
        {"kod": "BILZ103", "ad": "Bilgisayar Muhendisligine Giris", "akts": 2, "not": 85},
        {"kod": "BILZ101", "ad": "C ile Programlama", "akts": 3, "not": 80},
        {"kod": "BILZ105", "ad": "Matematik I", "akts": 7, "not": 75}
    ],
    "etiketler": ["1.sinif", "guz_donemi", "orgun_ogretim"]
}

json_dosya = "veri.json"
msgpack_dosya = "veri.msgpack"

# 2. JSON Biçiminde Kaydetme (Metin tabanlı)
# separators=(',', ':') gereksiz boşlukları kaldırarak en sıkı JSON boyutunu ölçmemizi sağlar
with open(json_dosya, "w", encoding="utf-8") as f:
    json.dump(ornek_veri, f, ensure_ascii=False, separators=(",", ":"))

# 3. MessagePack Biçiminde Kaydetme (İkili / Binary tabanlı)
with open(msgpack_dosya, "wb") as f:
    packed_data = msgpack.packb(ornek_veri, use_bin_type=True)
    f.write(packed_data)

# 4. Boyut ve Yapı Karşılaştırması
json_boyut = os.path.getsize(json_dosya)
msgpack_boyut = os.path.getsize(msgpack_dosya)
fark = json_boyut - msgpack_boyut
tasarruf_orani = (fark / json_boyut) * 100

print("=== BİÇİM KARŞILAŞTIRMA SONUÇLARI ===")
print(f"JSON Dosya Boyutu        : {json_boyut} bayt")
print(f"MessagePack Dosya Boyutu : {msgpack_boyut} bayt")
print(f"Boyut Farkı              : {fark} bayt (%{tasarruf_orani:.2f} daha küçük)\n")

with open(json_dosya, "r", encoding="utf-8") as f:
    print("--- JSON Ham İçerik (Okunabilir Metin) ---")
    print(f.read(), "\n")

with open(msgpack_dosya, "rb") as f:
    ham_bayt = f.read()
    print("--- MessagePack Ham İçerik (Hexadecimal / Bayt Gösterimi) ---")
    print(ham_bayt.hex(" "))

# 5. Ters Serileştirme (Deserialization) Doğrulaması
with open(json_dosya, "r", encoding="utf-8") as f:
    okunan_json = json.load(f)

with open(msgpack_dosya, "rb") as f:
    okunan_msgpack = msgpack.unpackb(f.read(), raw=False)

assert okunan_json == okunan_msgpack == ornek_veri
print("\n[DOĞRULAMA]: Her iki dosyadan geri okunan veriler orijinal veriyle %100 aynıdır.")