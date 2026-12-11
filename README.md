# Dispanser Kavşağı — Uyarlamalı Sinyal Kontrolü

Kırıkkale Üniversitesi, Elektrik-Elektronik Mühendisliği Bitirme Projesi (2026–2027 Güz).

## Amaç
Kırıkkale Dispanser Kavşağı'nın saha verisine dayalı SUMO modelini oluşturmak; sabit süreli ve bulanık mantıklı uyarlamalı sinyal planlarını aynı trafik talebi ve rastgele tohumlarla karşılaştırmak.

## Mevcut durum (11 Aralık 2026)
- Kavşağın SUMO modeli kuruldu (`Dispanser_v4/`); ağ NETEDIT ile kendi bilgisayarımda açılıp kaydedildi.
- Kol bazında saha sayımı yapıldı: 25–27 Kasım 2026, 5 oturum × kol başına 15 dk (yalnız otomobil).
- Ana bulvar sinyal süreleri kronometreyle ölçüldü; yan yol ışıklarının sırası gözlendi (aşağıda "Faz süreleri").
- Bulanık mantıklı uyarlamalı kontrolcü yazıldı ve sabit planla 5 tohumda karşılaştırıldı (aşağıda "Sonuçlar").
- Rapor, poster ve başvuru dosyası `docs/` klasöründe.
- Henüz yapılmayanlar: araç türü ayrımlı 15 dakikalık deneme sayımı, yan yol yeşil ve sarı sürelerinin kronometreyle ölçülmesi, elle çizilmiş kroki fotoğrafı, modelin saha verisiyle kalibrasyonu.

## Başarı ölçütü
- Ortalama gecikme: saniye/araç (araç başına `timeLoss + departDelay`; 0–3600 s arasında yola çıkıp yolculuğunu tamamlayan araçlar).
- Kuyruk uzunluğu: yaklaşım şeritlerinde duran (< 0,1 m/s) araç sayısının 0–3600 s ortalaması.
- Ek ölçüt: araç başına CO₂ (g/araç).
- Hedef fark: ___ (danışmanla belirlenecek)
- Ölçülmüş karşılaştırma sonucu: saha talebinin %70'inde ortalama gecikme 189,8 → 144,0 s/araç, %24,1 azalma (eşleştirilmiş t-testi p = 0,019; 5 tohum).

## Kroki

![Kroki](data/kroki.png)

- Dijital kroki: `data/kroki.svg` ve `data/kroki.png`. Geometri SUMO modelinden çizildi; S1–S8 sinyal gruplarını ve kol sayımlarını gösterir.
- Elle çizilmiş kroki fotoğrafı: `data/kroki.jpg` (___ yüklenecek).
- Şerit sayıları ve izin verilen dönüşler sahada doğrulanacak.

## Kavşak düzeni
Ana bulvarın iki yönü aynı anda yeşil alır. Üstten gelen yol yalnız kavşağa giriş yönündedir ve merkezden önce ikiye ayrılır: bir kol merkeze girmeden ayrı ışıkla ana yola katılır (S4), diğeri merkezdeki ışıktan geçer (S3) ve sola ya da sağ alttaki yola devam eder. Sağ üstteki yan yol (S5) ve sağ alttaki yoldan giriş (S7) ışıkla kontrol edilir. Ana bulvarda bu iki yan yolun kavşağında da merkezdeki ışıkla aynı sürelerde çalışan ışıklar vardır (S6, S8). Sol alttaki giriş ışıksızdır.

## Faz süreleri

Ayrıntılı form ve üç döngünün tur zamanları: `data/faz_olcum_formu.md`.

| Işık grubu | Yeşil (s) | Sarı (s) | Kırmızı (s) | Döngü (s) | Kaynak |
|---|---|---|---|---|---|
| S1, S2, S6, S8 — ana bulvar ışıkları | 26 | 3 | 26 | 55 | Kronometre ölçümü; döngüler eşit gözlendi; dört ışık aynı sürelerde çalışıyor |
| S3, S4, S5, S7 — yan yol ışıkları | ≈23* | ≈3* | ≈29* | 55 | Gözlem: ana bulvar kırmızıyken yeşil, ana bulvar yeşile dönmeden önce sarı |

\* Ölçülmedi; gözlemden ve yan yol sarısının da 3 s olduğu varsayımından hesaplandı (yeşil + sarı = ana bulvarın 26 s kırmızısı). Kronometreyle doğrulanacak.

- Tüm kırmızı süresi ve yeşilden önce kırmızı ile sarının birlikte yanıp yanmadığı: ___ (gözlenecek).
- 01.00–06.00 arası ışıklar sarı yanıp sönüyor (30 Kasım 2026, 01.45 araçla geçişte de gözlendi).
- Modeldeki sabit plan (`Dispanser_v4/sinyal_saha.tll.xml`): ana 26 s yeşil + 3 s sarı, yan 23 s yeşil + 3 s sarı.

## Saha sayımı

Kol başına 15 dakikalık sayımlar, kırmızı süreler dâhil; 5 oturum: 25 Kasım 08.30 ve 18.00, 26 Kasım 13.00, 27 Kasım 10.30 ve 20.30. Yalnız otomobil sayıldı.

| Kol | Ortalama (otomobil/dk) | Saatlik karşılığı (×60) |
|---|---|---|
| Ana yol, soldan sağa (yan katılımlardan önce) | 29 | 1740 |
| Ana yol, sağdan sola (yan katılımlardan önce) | 32 | 1920 |
| Sağ üstten ana yola bağlanan yan yol | 6 | 360 |
| Üstten gelip merkeze girmeden ayrılan kol | 8 | 480 |
| Üstten kavşak merkezine giren kol | 17 | 1020 |

- Oturum bazındaki ham sayımlar: ___ (aktarılacak).
- Araç türü ayrımlı 15 dakikalık deneme sayımı (`data/sayim_formu.md`): ___ (yapılacak).

## Araç türü kararları

- Otomobil, ağır vasıta ve motosiklet ayrı sütunlarda sayılır.
- Scooter, elektrikli bisiklet ve triportör ayrı bir "diğer iki/üç tekerli" sütununda sayılır; SUMO'da ayrı `vType` (moped sınıfı) olarak modellenir.
- Polis, itfaiye ve ambulans sayılır ama ayrı işaretlenir; ilk model sürümünde dışarıda bırakılır.

## Model ve uyarlamalı kontrolcü

`Dispanser_v4/uyarlamali_kontrol.py`: Python–TraCI ile bulanık mantıklı yeşil süre kontrolcüsü.

- Dört sinyal programı (`C`, `NE`, `SE`, `R_stop`) sahadaki gibi eşzamanlı; faz sırası ana yeşil → sarı (3 s) → yan yeşil → sarı (3 s).
- En az süreden sonra her saniye iki giriş okunur: yeşil alan yaklaşımda şerit başına araç (Qg) ve kırmızıda bekleyen yaklaşımda şerit başına duran araç (Qr).
- Üçgen üyelik fonksiyonları (Az: 0–4, Orta: 2–8, Çok: 6–10), 9 kurallı tablo ve ağırlıklı ortalama ile "uzat" derecesi (0–1) hesaplanır; 0,5 altında ya da en çok yeşile ulaşınca faz biter.
- Sınırlar (tasarım parametresi): ana yeşil 10–50 s, yan yeşil 8–40 s.

## Sonuçlar (saha talebinin %70'i, 5 tohum)

| Ölçüt | Sabit (ort. ± SS) | Bulanık (ort. ± SS) | Değişim | p |
|---|---|---|---|---|
| Gecikme (s/araç) | 189,8 ± 31,9 | 144,0 ± 9,4 | −%24,1 | 0,019 |
| Ortalama kuyruk (araç) | 33,9 ± 7,3 | 29,8 ± 3,4 | −%12,0 | 0,32 |
| En büyük kuyruk (araç) | 80,4 ± 12,4 | 100,4 ± 18,7 | +%24,9 | 0,13 |
| CO₂ (g/araç) | 218,6 ± 23,0 | 197,2 ± 7,5 | −%9,8 | 0,12 |

- Yalnız gecikmedeki azalma 5 tohumla istatistiksel olarak anlamlı (eşleştirilmiş t-testi; farkın %95 güven aralığı 12,4–79,1 s).
- Bulanık plan en büyük anlık kuyruğu artırdı; kural tablosu karşı yön kuyruğuna daha erken yanıt verecek biçimde ayarlanacak.
- Saha talebinin tamamında iki planda da araçlar süre içinde boşalmadı (ayrıntı: `Dispanser_v4/sonuclar/OZET.md`); bu düzeydeki fark sonuç olarak kullanılmıyor.
- Hedefle karşılaştırma: ___ (hedef fark belirlenince).
- Tohum bazında sonuçlar: `Dispanser_v4/sonuclar/karsilastirma.csv`, `karsilastirma_emisyon.csv`.

**Sınırlılık:** Model henüz saha verisiyle kalibre edilmedi (üst giriş kolunun şerit sayısı, yan yol yeşil süreleri ve dönüş payları). Bu sayılar yöntemin çalıştığını gösterir; Dispanser Kavşağı için nihai sonuç değildir. Bir önceki V4 denemesinde (%100 talep, sabit plan) saat sonunda 1594–1716 araç ağa giremeden bekledi; ana yolda soldan sağa ~%85, sağdan sola ~%64, üstten girişte ~%48 geçirilebildi.

## Hesaplama ortamı
- İşletim sistemi: Windows 11
- SUMO: 1.28.0 (NETEDIT, SUMO-GUI)
- Python: 3.14.0 (`py --version`)
- Python–SUMO bağlantısı: `traci` (`import traci` başarılı, 4 Aralık 2026)

## Çalıştırma

Ayrıntılar: `Dispanser_v4/OKU.txt`.

1. **Sabit plan (Python gerekmez):** SUMO-GUI → File → Open Simulation → `Dispanser_v4/gui_sabit_70.sumocfg` → Play. Ya da `sabit_gui_calistir.bat`.
2. **Bulanık plan (Python gerekmez):** `Dispanser_v4/gui_bulanik_70.sumocfg`. Bu senaryo, kontrolcünün tohum 1'de verdiği faz sürelerinin kaydını (`sinyal_bulanik_kayit.tll.xml`) oynatır ve canlı kontrolcüyle aynı sonucu verir.
3. **Canlı bulanık kontrolcü:** `Dispanser_v4` klasöründe `py uyarlamali_kontrol.py --gui --mod bulanik --tohum 1 --olcek 0.7` (ya da `bulanik_gui_calistir.bat`).
4. **Tam karşılaştırma (pencere açmadan):** `py uyarlamali_kontrol.py` (5 tohum, %100 ve %70 talep); CO₂ ile: `py uyarlamali_kontrol.py --olcek 0.7 --emisyon`.

Yol ağını düzenlemek için NETEDIT ile `Dispanser_v4/kavsak_v3.net.xml` dosyasını aç.

### Kendi bilgisayarımda ilk çıktı (6 Aralık 2026)
- Ağ NETEDIT 1.28.0'da açılıp `Dispanser_v4/dispanser_netedit.net.xml` olarak kaydedildi; bu ağla sonuçlar değişmiyor.
- SUMO-GUI'de `gui_sabit_70.sumocfg` (tohum 1, %70 talep) sonuna kadar çalıştı: 3470 araç, ortalama gecikme 210,8 s/araç. Bu, karşılaştırmadaki tohum 1 sabit plan sonucuyla aynıdır.
- 30. dakika ekran görüntüleri: `Dispanser_v4/sonuclar/bilgisayarimda/`.
- Canlı Python kontrolcüsünün kendi bilgisayarımda çalıştırılması: ___.

## Klasör yapısı
- `Dispanser_v3/`: ilk şematik ağ ve sentetik deneme dosyaları.
- `Dispanser_v4/`: saha senaryosu, sinyal planları, kontrolcü betiği ve sonuçlar.
- `data/`: kroki, sayım formu, faz ölçüm formu.
- `docs/`: rapor (öğrenci numarası çıkarılmış kopya), poster ve başvuru dosyası (PDF).

## Literatür özeti

Science AI Journal ile "adaptive traffic signal control SUMO intersection delay" araması sonucunda 13 çalışma karşılaştırıldı (4 Aralık 2026). Bu çalışmalar pekiştirmeli öğrenme, kuyruk teorisi, Markov zinciri analizi, dijital ikiz ve sensör ağı tabanlı yöntemlerle kavşak sinyal performansını iyileştirmeyi hedefliyor; en sık kullanılan başarım ölçütleri araç gecikmesi ve seyahat/bekleme süresidir. SUMO, çalışmaların çoğunda doğrulama ortamı olarak kullanılmıştır (ör. DeepSIGNAL-ITS, FLDQN). Projeye en yakın çalışma, izole kavşakta gecikme ve optimum çevrim süresini analitik olarak inceleyen Markov gecikme yaklaşımıdır (Transportation Research Record, 2026); izole kavşakta toplam gecikmeyi azaltan dijital ikiz tabanlı uyarlamalı kontrol de (Sustainability, 2024) benzer ölçütü kullanır. Karşılaştırılan çalışmaların neredeyse tamamı simülasyona dayanır ve yalnız birinde sahada toplanmış trafik verisi kullanılmıştır; bu proje, gerçek bir kavşakta (Kırıkkale Dispanser Kavşağı) sahada sayılan trafikle beslenen SUMO modeli üzerinden sabit süreli ve uyarlamalı planı gecikme ve kuyruk ile karşılaştırarak bu boşluğa katkı sunmayı amaçlar.

### Kaynaklar
1. X. Yue, Y. Zhang, Z. Li, Y. Zhou, "Signal Timing Optimization for Mixed Connected Automated Traffic Based on a Markov Delay Approximation," *Transportation Research Record*, 2026. doi:10.1177/03611981261475645
2. H. Zhu, F. Sun, K. Tang, H. Wu, J. H. Feng, Z. Tang, "Digital Twin-Enhanced Adaptive Traffic Signal Framework under Limited Synchronization Conditions," *Sustainability*, 2024. doi:10.3390/su16135502
3. M. M. Medvei, A.-V. Bordei, Ș. L. Niță, N. Ţăpuş, "DeepSIGNAL-ITS—Deep Learning Signal Intelligence for Adaptive Traffic Signal Control in Intelligent Transportation Systems," *Applied Sciences*, 2025. doi:10.3390/app15179396
4. G. Zhang, F. Chang, H. Huang, Z. Zhou, "Dual-Objective Reinforcement Learning-Based Adaptive Traffic Signal Control for Decarbonization and Efficiency Optimization," *Mathematics*, 2024. doi:10.3390/math12132056
5. A. W. Mamond, M. Kundroo, S. Yoo, S. Kim, T. Kim, "FLDQN: Cooperative Multi-Agent Federated Reinforcement Learning for Solving Travel Time Minimization Problems in Dynamic Environments Using SUMO Simulation," *Sensors*, 2025. doi:10.3390/s25030911

## Sıradaki adım
Sahada yan yol yeşil ve sarı sürelerini kronometreyle doğrulamak, kroki fotoğrafını eklemek, araç türü ayrımlı deneme sayımını yapmak; üst giriş kolunun şerit sayısını ve dönüş paylarını ölçüp modeli kalibre etmek.
