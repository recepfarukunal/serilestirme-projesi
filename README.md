# Veri Serileştirme Biçimleri: JSON ve MessagePack Karşılaştırması

## 1. Proje Amacı
Bu proje, programlama dillerinin belleğinde (RAM) tutulan karmaşık veri yapılarının, diske kaydedilmek veya ağ üzerinden iletilmek üzere nasıl düz bir yapıya dönüştürüldüğünü (serileştirme) ve ardından tekrar geri çözüldüğünü (deserileştirme) incelemeyi amaçlamaktadır.

## 2. Yöntem ve Uygulama
Kapsamlı bir üniversite öğrencisi veri seti (`oğrenci_id`, `ad_soyad`, `gano`, `iç içe ders listeleri` ve `etiketler`) Python üzerinde tanımlanmıştır.
* **JSON Kaydı:** Karakter tabanlı UTF-8 formatında, gereksiz boşluklar temizlenerek diske yazılmıştır.
* **MessagePack Kaydı:** İkili (binary) formatta, verinin tip ve uzunluğunu belirten özel bayt etiketleriyle paketlenmiştir.

## 3. Biçim Karşılaştırması

| Karşılaştırma Kriteri | JSON (`veri.json`) | MessagePack (`veri.msgpack`) |
| :--- | :--- | :--- |
| **Boyut** | ~366 bayt | ~287 bayt |
| **Veri Temsili** | UTF-8 Metin (ASCII karakterler) | İkili (Binary) Bayt Dizisi |
| **Sözdizimi Yükü** | Süslü parantez, tırnak, iki nokta (ek yük) | Yok (1 baytlık tip başlıkları) |
| **Okunabilirlik** | Yüksek (Doğrudan metin editörüyle) | Düşük (Çözücü / Hex görüntüleyici gerekir) |

**Boyut Kazanımı:** MessagePack, aynı veriyi hiçbir kayıp olmadan JSON formatına kıyasla **yaklaşık %21 daha az yer kaplayarak saklamıştır.

## 4. Sonuç ve Değerlendirme

### Bulguların Beklenen Davranışla Karşılaştırılması
Teorik olarak, metin tabanlı formatlar karakter bazlı serileştirme yaptığı için (tırnak, parantez vb.), ikili (binary) formatların daha küçük olması beklenir. Yapılan deney, bu beklentiyle örtüşerek MessagePack'in belirgin bir depolama avantajı sağladığını kanıtlamıştır.

### Sınırlılıklar
1. **Okunabilirlik Zorluğu:** İkili format insan tarafından doğrudan okunamadığı için hata ayıklama süreçlerinde mutlaka özel çözücülere ihtiyaç duyar.
2. **Şemasız Veri Tekrarı:** Hem JSON hem de MessagePack şemasız olduğu için, dizi içindeki her bir nesnede `"kod"`, `"ad"` gibi anahtarlar tekrar saklanır; bu da Protobuf gibi şema tabanlı formatlara kıyasla boyut avantajını sınırlar.

### Çıkarımlar
1. **Ağ Trafiği ve Bant Genişliği Verimliliği:** Gerçek zamanlı veri trafiğinin yoğun olduğu sistemlerde (IoT sensör ağları, oyun sunucuları), MessagePack kullanımı bant genişliği tüketimini önemli oranda düşürür.
2. **Kullanım Senaryosuna Göre Seçim:** İnsan müdahalesi, manuel düzenleme ve kolay hata ayıklama gerektiren durumlarda JSON; makineden makineye hızlı ve yüksek hacimli veri aktarımında ise MessagePack tercih edilmelidir.

## 5. Çalıştırma Talimatı
1. `pip install msgpack` komutuyla gerekli kütüphaneyi kurun.
2. `py karsilastirma.py` (veya python karsilastirma.py) komutuyla kodu çalıştırın.
3. Çıktıda oluşan `veri.json` ve `veri.msgpack` dosyalarını inceleyin.
