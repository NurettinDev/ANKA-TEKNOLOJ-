# Terminal Çıktıları

 1.Publisher, Subscriber ve Düzensiz Aralık Kontrolü
[Publisher ve Subscriber]
`imu_publisher` 50 Hz yayın yaparken `imu_subscriber` ivme/jiroskop değerlerini ve 2 saniyelik özetleri basar; ayrıca `dt=2280.8 ms` gecikmesinde `Duzensiz aralik` uyarısının tetiklenip sayaçta (`duzensiz aralik: 1`) işlendiği görülür.

 2.Yayın Frekansı (`ros2 topic hz /imu/data`)
[Topic Hz]
`/imu/data` topic'inin hedef 50 Hz (~20 ms) değerinde kararlı aktığını gösterir (`average rate: ~49.99 Hz`, `min: 0.019s`, `max: 0.022s`, `std dev: 0.00049s`).

 3.Ham Mesaj İçeriği (`ros2 topic echo /imu/data --once --flow-style`)
[Topic Echo]
Ağa çıkan tek bir `sensor_msgs/msg/Imu` mesajında `frame_id: imu_link`, zaman damgası, Z ekseni yerçekimi (`9.79 m/s²`), düşük genlikli ivme/açısal hız ve `orientation_covariance[0] = -1.0` değerlerini doğrular.

4.Topic ve QoS Doğrulaması (`ros2 topic info /imu/data -v`)
[Topic Info]
Publisher ve subscriber aktif çalışırken `/imu/data` topic'inde `1 publisher / 1 subscriber` eşleştiğini ve her iki düğümün de `BEST_EFFORT` + `VOLATILE` QoS profiliyle haberleştiğini gösterir.