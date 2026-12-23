# ATV otomatik M3U (deneysel)

ATV'nin [resmî canlı yayın sayfasını](https://www.atv.com.tr/canli-yayin) Streamlink ile çözümleyip `ATV.m3u` dosyasını GitHub Actions ile belirli aralıklarla yeniler.

## Kullanım
1. **Actions > Refresh ATV M3U > Run workflow** ile ilk çalıştırmayı başlatın.
2. Başarılı çalışmadan sonra `ATV.m3u` dosyasını kontrol edin.
3. Televizo'ya uzak M3U adresi olarak `https://raw.githubusercontent.com/eagle8935/deneme/main/ATV.m3u` girin.
4. Televizo'da oynatma listesinin otomatik yenilemesini açın (uygulamanın desteklediği en sık aralık).
5. Yayını Xiaomi TV Box üzerinde deneyin.

## Sınırlar
- GitHub Actions zamanlanmış işleri tam saatinde çalışmayabilir.
- GitHub'da oluşan bağlantı sürelidir; IP/adres, çerez veya bölge kısıtlaması nedeniyle İsviçre'de çalışmayabilir.
- M3U dosyasının güncellenmesi, Televizo'nun o dosyayı otomatik okuduğu anlamına gelmez. Televizo listeyi yenilemelidir.
- Kaynak çözümlenemediğinde mevcut M3U dosyası korunur; bu eski bağlantının süresi geçmiş olabilir.
- Bu sistem video akışını yeniden yayınlamaz, DRM aşmaz veya coğrafi erişim engelini aşmayı amaçlamaz.
- Yayıncı erişim ve kullanım koşullarına uyun.

**Önemli:** Üçüncü tarafların kullanabileceği geçici yayın bağlantıları halka açık `ATV.m3u` dosyasına yazılır. Bu yüzden yalnızca herkese açık ve kullanımına izin verilen yayın adresleriyle kullanın.
