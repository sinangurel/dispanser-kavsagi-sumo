# Dispanser Kavşağı — Uyarlamalı Sinyal Kontrolü

## Amaç
Kırıkkale Dispanser Kavşağı’nın saha verisine dayalı SUMO modelini oluşturmak; sabit süreli ve uyarlamalı sinyal planlarını aynı trafik talebi ve rastgele tohumlarla karşılaştırmak.

## Mevcut durum
- SUMO kurulup çalıştırıldı.
- İlk kavşak modeli oluşturuldu ve yol bağlantıları gözlemlere göre düzeltildi.
- Model ve sentetik deneme trafiği `Dispanser_v3/` klasörüne eklendi.
- Saha araç sayımı ve gerçek sinyal süresi ölçümleri henüz yapılmadı.
- Modelin saha doğrulaması ve uyarlamalı kontrol algoritması henüz tamamlanmadı.

Mevcut model şematiktir. Deneme trafiği gerçek saha sayımı değildir.

## Başarı ölçütü
- Ortalama gecikme: saniye/araç.
- Kuyruk uzunluğu: araç sayısı.
- Hedef fark: ___
- Ölçülmüş karşılaştırma sonucu: ___

Gecikme tanımı ve kuyruk ölçüm yöntemi karşılaştırmalardan önce belirlenecektir.

## Kavşak düzeni
Üstten gelen yol yalnızca kavşağa giriş yönündedir. Erken sağa ayrılan kolun ayrı ışığı vardır. Kavşak içinden sağ alttaki yola devam edilebilir. Sağ alttaki yoldan kavşağa giriş ışıkla kontrol edilir.

- Saha krokisi: henüz eklenmedi.
- Kol ve şerit bilgileri: sahada doğrulanacak.
- İzin verilen dönüşler: sahada doğrulanacak.
- Üç döngülük faz süresi tablosu: henüz ölçülmedi.
- Model dosyası: `Dispanser_v3/kavsak_v3.net.xml`

Modeldeki ışık süreleri geçici deneme değerleridir.

## Veri toplama
İlk saha çalışmasında:
- Kavşak kolları, şeritler, dönüşler ve yaya geçitleri gözlenecek.
- Sinyal gruplarının faz sırası ve süreleri üç döngü boyunca kaydedilecek.
- Tek giriş kolunda 15 dakikalık deneme sayımı yapılacak.
- Sayımlar 5 dakikalık aralıklarda; yön ve araç türüne göre tutulacak.

Ölçüm tarihi: ___  
Seçilen kol: ___  
Başlangıç–bitiş saati: ___  
Gözlem sorunları: ___

Eksik ölçümler sıfır olarak yazılmayacaktır. Tek koldaki deneme sayımı tüm kavşağı temsil ediyor kabul edilmeyecektir.

## Blok şema
Saha krokisi → SUMO yol ağı  
Saha sayımı → talep/rota dosyası  
Ölçülen faz süreleri → sabit süreli referans plan  

SUMO ağı + aynı talep ve rastgele tohumlar  
→ sabit süreli plan / en az–en çok yeşil sınırları olan uyarlamalı denetleyici (Python–TraCI)  
→ ortalama gecikme ve kuyruk uzunluğu ölçümü  
→ saha verisiyle doğrulama ve yöntemlerin karşılaştırılması

Modeli ayarlamak ve doğrulamak için kullanılacak ölçümler ayrılacaktır.

## Hesaplama ortamı
- İşletim sistemi: win11
- SUMO sürümü: 1.28.0
- Python sürümü: 3.14.0
- Python–SUMO bağlantısı: `traci`
- Diğer paketler: ___

## Çalıştırma
1. Depoyu indirip ZIP içeriğini bir klasöre çıkar.
2. SUMO-GUI programını aç.
3. File → Open Simulation menüsünden `Dispanser_v3/deneme.sumocfg` dosyasını seç.
4. Oynat düğmesine bas.

Yol ağını düzenlemek için NETEDIT ile `Dispanser_v3/kavsak_v3.net.xml` dosyasını aç.

## Klasör yapısı
- `Dispanser_v3/`: mevcut ağ, düzenlenebilir kaynaklar ve sentetik deneme dosyaları.
- `data/`: saha krokisi, sayım formları ve faz ölçümleri için oluşturulacak.
- `scripts/`: kontrol ve analiz kodları için oluşturulacak.
- `results/`: sonuç tabloları ve grafikler için oluşturulacak.

## Ortam kontrolü
PowerShell'de şu komutları çalıştır:

- `sumo --version` → SUMO sürüm bilgisi görülmeli.
- `python --version` → Python sürüm bilgisi görülmeli.
- `python -c "import traci; print('TraCI içe aktarma başarılı')"` → başarı mesajı görülmeli.

Komut bulunamazsa ilgili kurulum/PATH ayarı; `ModuleNotFoundError` görülürse kullanılan Python ortamındaki paket erişimi kontrol edilmelidir.

Bu kontroller, modelin saha doğrulamasının yapıldığı anlamına gelmez.

## Sıradaki adım
Saha krokisini tamamlamak, üç döngülük sinyal sürelerini ölçmek ve tek kolda 15 dakikalık deneme sayımını yaparak ham verileri depoya eklemek.


## Kroki

Elle çizilmiş kavşak krokisi: `data/kroki.jpg` (___ yüklenecek).

## Faz süreleri

Gündüz sabit süreli çalışma, ana bulvarın iki yönü eşzamanlı (saha gözlemi):

| Işık grubu | Yeşil (s) | Sarı (s) | Tüm kırmızı (s) | Kırmızı (s) | Döngü (s) |
|---|---|---|---|---|---|
| Ana bulvar, iki yön | 26 | 3 | ___ | 26 | 55 |
| Yan kollar ve kavşak girişi | ___ | ___ | ___ | ___ | ___ |

- 01.00–06.00 arası ışıklar sarı yanıp sönüyor (30 Kasım 2026, 01.45 araçla geçişte de gözlendi).
- 3 döngünün ayrı ayrı kaydı: ___
- Yan kol süreleri ölçülmedi; modelde 23 s yeşil + 3 s sarı varsayıldı [doğrulanmalı].

## Saha sayımı

Kol başına 15 dakikalık sayımlar, kırmızı süreler dâhil; 5 oturum: 25 Kasım 08.30 ve 18.00, 26 Kasım 13.00, 27 Kasım 10.30 ve 20.30. Yalnız otomobil sayıldı.

| Kol | Ortalama (otomobil/dk) | Saatlik karşılığı (×60) |
|---|---|---|
| Ana yol, soldan sağa (yan katılımlardan önce) | 29 | 1740 |
| Ana yol, sağdan sola (yan katılımlardan önce) | 32 | 1920 |
| Sağ üstten ana yola bağlanan yan yol | 6 | 360 |
| Üstten gelip merkeze girmeden ayrılan kol | 8 | 480 |
| Üstten kavşak merkezine giren kol | 17 | 1020 |

Oturum bazındaki ham sayımlar: ___ (aktarılacak).

Araç türü ayrımlı 15 dakikalık deneme sayımı (`data/sayim_formu.md`): ___ (yapılacak).

## Araç türü kararları

- Otomobil, ağır vasıta ve motosiklet ayrı sütunlarda sayılır.
- Scooter, elektrikli bisiklet ve triportör ayrı bir "diğer iki/üç tekerli" sütununda sayılır; SUMO'da ayrı `vType` (moped sınıfı) olarak modellenir.
- Polis, itfaiye ve ambulans sayılır ama ayrı işaretlenir; ilk model sürümünde dışarıda bırakılır.

## İlk saha senaryosu (V4)

`Dispanser_v4/saha.sumocfg`: V3 ağı + ölçülen ana yol sinyali + otomobil ortalamaları, 1 saat, 5 tohum.

Sonuç: model sayılan talebi taşıyamadı. Saat sonunda 1594–1716 araç ağa giremeden bekledi. Ana yolda soldan sağa ~%85, sağdan sola ~%64, üstten girişte ~%48 geçirilebildi. Bu bir kalibrasyon sorunudur, gerçek kavşak sonucu değildir. Kontrol edilecekler: üst giriş kolunun şerit sayısı, yan kol yeşil süreleri, kuyruğun her döngüde boşalıp boşalmadığı.

## Ortam

- SUMO: 1.28.0
- Python: 3.14.0 (`py --version`)
- TraCI: `import traci` başarılı (4 Aralık 2026); paket sürümü 0.0.0 olarak raporlanıyor, SUMO 1.28.0 ile bağlantı testi yapılacak.

## Literatür özeti

Science AI Journal ile "adaptive traffic signal control SUMO intersection delay" araması sonucunda 13 çalışma karşılaştırıldı (4 Aralık 2026). Bu çalışmalar pekiştirmeli öğrenme, kuyruk teorisi, Markov zinciri analizi, dijital ikiz ve sensör ağı tabanlı yöntemlerle kavşak sinyal performansını iyileştirmeyi hedefliyor; en sık kullanılan başarım ölçütleri araç gecikmesi ve seyahat/bekleme süresidir. SUMO, çalışmaların çoğunda doğrulama ortamı olarak kullanılmıştır (ör. DeepSIGNAL-ITS, FLDQN). Projeye en yakın çalışma, izole kavşakta gecikme ve optimum çevrim süresini analitik olarak inceleyen Markov gecikme yaklaşımıdır (Transportation Research Record, 2026); izole kavşakta toplam gecikmeyi azaltan dijital ikiz tabanlı uyarlamalı kontrol de (Sustainability, 2024) benzer ölçütü kullanır. Karşılaştırılan çalışmaların neredeyse tamamı simülasyona dayanır ve yalnız birinde sahada toplanmış trafik verisi kullanılmıştır; bu proje, gerçek bir kavşakta (Kırıkkale Dispanser Kavşağı) sahada sayılan trafikle beslenen SUMO modeli üzerinden sabit süreli ve uyarlamalı planı gecikme ve kuyruk ile karşılaştırarak bu boşluğa katkı sunmayı amaçlar.

### Kaynaklar
1. X. Yue, Y. Zhang, Z. Li, Y. Zhou, "Signal Timing Optimization for Mixed Connected Automated Traffic Based on a Markov Delay Approximation," *Transportation Research Record*, 2026. doi:10.1177/03611981261475645
2. H. Zhu, F. Sun, K. Tang, H. Wu, J. H. Feng, Z. Tang, "Digital Twin-Enhanced Adaptive Traffic Signal Framework under Limited Synchronization Conditions," *Sustainability*, 2024. doi:10.3390/su16135502
3. M. M. Medvei, A.-V. Bordei, Ș. L. Niță, N. Ţăpuş, "DeepSIGNAL-ITS—Deep Learning Signal Intelligence for Adaptive Traffic Signal Control in Intelligent Transportation Systems," *Applied Sciences*, 2025. doi:10.3390/app15179396
4. G. Zhang, F. Chang, H. Huang, Z. Zhou, "Dual-Objective Reinforcement Learning-Based Adaptive Traffic Signal Control for Decarbonization and Efficiency Optimization," *Mathematics*, 2024. doi:10.3390/math12132056
5. A. W. Mamond, M. Kundroo, S. Yoo, S. Kim, T. Kim, "FLDQN: Cooperative Multi-Agent Federated Reinforcement Learning for Solving Travel Time Minimization Problems in Dynamic Environments Using SUMO Simulation," *Sensors*, 2025. doi:10.3390/s25030911

## Uyarlamalı kontrolcü (ilk sürüm)

`Dispanser_v4/uyarlamali_kontrol.py`: Python–TraCI ile bulanık mantıklı yeşil süre kontrolcüsü.

- Ana bulvarın iki yönü sahadaki gibi eşzamanlı; faz sırası ana yeşil → sarı (3 s) → yan yeşil → sarı (3 s).
- En az süreden sonra her saniye iki giriş okunur: yeşil alan yaklaşımda şerit başına araç (Qg) ve kırmızıda bekleyen yaklaşımda şerit başına duran araç (Qr).
- Üçgen üyelik fonksiyonları (Az/Orta/Çok), 9 kurallı tablo ve ağırlıklı ortalama ile "uzat" derecesi (0–1) hesaplanır; 0,5 altında ya da en çok yeşile ulaşınca faz biter.
- Sınırlar (tasarım parametresi): ana yeşil 10–50 s, yan yeşil 8–40 s.
- Sabit plan: ana 26 s (sahada ölçüldü), yan 23 s (varsayım).

Çalıştırma: `Dispanser_v4` klasöründe `py uyarlamali_kontrol.py` (5 tohum, %100 ve %70 talep). İzlemek için: `py uyarlamali_kontrol.py --gui --mod bulanik --tohum 1 --olcek 0.7`.

İlk sonuç (`Dispanser_v4/sonuclar/OZET.md`): %70 talepte ortalama gecikme sabit planda 189,8 s/araç, bulanık kontrolde 144,0 s/araç (%24,1 azalma; 5 tohum). %100 talepte iki yöntemde de araçlar süre içinde boşalmadığından fark sonuç olarak kullanılmıyor. Model henüz kalibre edilmediği için bu sayılar yöntemin çalıştığını gösterir, Dispanser için nihai sonuç değildir.
