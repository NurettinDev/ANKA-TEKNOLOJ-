Yayınlanacak veriyi direkt Ros2 nin standart sensor_msgs/msg/Imu mesaj tipini seçtim.Sahte IMU verisini de şunu düşünerek oluşturdum:Sensörün hafif sallandığı durum ve bunun için oluşturulan 6 eksenli sahte hareket verisi var.

## Publisher'ın Görevi

- `imu_publisher` node'u, `/imu/data` topic'ine 50 Hz hızında (20 ms'de bir) `sensor_msgs/msg/Imu` mesajı yayınlar.
- Yayın düzeni bir zamanlayıcı (`create_timer`) ile sağlanır: her 20 ms'de `publish_imu` fonksiyonu çalışır.
- Her mesajda önce zaman damgası (`header.stamp`) ve `frame_id` (`imu_link`) atanır, sonra ivme ve açısal hız değerleri hesaplanıp doldurulur.
- Zaman değişkeni `t` her çağrıda 0.02 saniye artar, böylece sinüs ve kosinüs fonksiyonları zamanla düzgün değişen değerler üretir.

## Subscriber'ın Görevi

- `/imu/data` topic'ini dinler.
- Saniyede 2 kez ivme ve açısal hız değerlerini ekrana yazar.
- Ardışık mesajların zaman damgaları arasındaki farkı (dt) hesaplar. Beklenen 20 ms'den belirgin sapma olursa "düzensiz aralık" olarak sayar.
- Her 2 saniyede bir alınan toplam mesaj ve düzensiz aralık sayısını özet olarak basar.

## Kullanıdğım matematiksel fonksiyonlar ne işe yarıyor?

 "math.sin(t)","math.cos(t)" X ve Y eksenlerinde yumuşak ve periyodik salınım üretip sensörün hafif sallanmasını taklit eder. Sin ve cos birbirinden çeyrek periyot kaydığı için iki eksen aynı anda aynı değeri almaz. 
 "math.sin(2*t)","math.cos(2*t)"->Açısal hız eksenlerinde, ivmeye göre iki kat daha hızlı bir salınım üretir. İvme ve açısal hız sinyallerinin birbirinden ayırt edilebilir olması için farklı hızlar seçildi
"random.gauss(0, sigma)"-> Ortalaması 0,standart sapması `sigma` olan normal dağılımlı rastgele gürültü üretir.Gerçek sensörlerin ölçüm hatasını taklit eder.İvmede sigma = 0.02,açısal hızda 0.005 kullandım.
-Amaç sensörün hafif sallandığını göstermek olduğu için genlikler(ivmede 0.5 m/s², açısal hızda 0.1 rad/s)küçük seçildi.Z ekseninde sabit 9.81 m/s² var çünkü durağan bir IMU yerçekimini hep ölçer.
