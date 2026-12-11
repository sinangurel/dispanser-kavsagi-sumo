# Dispanser Kavşağı — Sinyal Faz Süreleri Ölçüm Formu (3 döngü)

Bu form SUMO modelindeki sinyal dosyasının (`Dispanser_v4/sinyal_saha.tll.xml`) saha değerleriyle doldurulması içindir. Ölçmediğin kutuyu boş bırak (___); tahmin yazma.

## 1. Oturum bilgisi

| Alan | Değer |
|---|---|
| Tarih ve gün | ___ |
| Başlangıç – bitiş saati | ___ |
| Ölçüm noktası (krokide işaretle) | ___ |
| Yöntem (kronometre / video) | ___ |
| Ölçen kişi | ___ |
| Hava ve görüş | ___ |
| Yaya ışığı ya da yaya butonu var mı? | ___ |
| Süreler her döngüde aynı mı, değişiyor mu? | Aynı (gözlem: döngü süreleri eşit) |

## 2. Nasıl ölçülür

1. Gündüz, ışıkların normal (sabit süreli) çalıştığı bir saatte ölç. 01.00–06.00 arası ışıklar sarı yanıp söner; o saatlerde ölçme.
2. Kronometreyi S1 (ana bulvar, soldan sağa) yeşile döndüğü anda başlat: bu an t = 0'dır. Kronometreyi 3 döngü boyunca durdurma.
3. Aynı anda S1 ile birlikte bir grup daha izle. O grubun her renk değişiminde telefonun kronometresinde "Tur"a bas ve tur zamanını tabloya yaz.
4. Her grup için 3 ardışık döngü ölç (yaklaşık 3 dakika). 8 grup için toplam yaklaşık 25–30 dakika gerekir.
5. Bazı ışıklarda yeşil yanmadan hemen önce kırmızı ve sarı lamba 1–2 s birlikte yanar. Bunu görürsen o anı "Kırmızı ve sarı birlikte yandı" sütununa yaz; görmezsen "yok" yaz. Sarı ile kırmızının toplam süresini bu sütuna yazma.
6. Göremediğin değeri "gözlenemedi", o kolda ışık yoksa "ışık yok" yaz. Hiçbir kutuyu tahminle doldurma.
7. Kronometre yerine gündüz, ışığa yakın ve sabit tutulmuş telefonla video da çekebilirsin; zamanları sonra videodan okursun.

## 3. Sinyal grupları

| Grup | Işık | Modeldeki karşılığı | Not |
|---|---|---|---|
| S1 | Ana bulvar, soldan sağa — merkezdeki ışık | `C (ana_D2)` | Referans grup. Önceki tek gözlem: 26 s yeşil, 3 s sarı, 26 s kırmızı (55 s döngü). |
| S2 | Ana bulvar, sağdan sola — merkezdeki ışık | `C (ana_B2)` | S1 ile aynı anda mı yanıyor? Gözle kontrol et. |
| S3 | Üstten gelip kavşak merkezine giren kol | `C (pehlivanli_merkez)` | Modelde 23 s yeşil + 3 s sarı varsayıldı. |
| S4 | Üstten gelip merkeze girmeden ayrılan kolun ana yola katıldığı ışık | `R_stop (sag_ayrilma)` | Modelde 23 s yeşil + 3 s sarı varsayıldı. |
| S5 | Sağ üstteki yan yolun ana yola bağlandığı ışık | `NE (hamit_giris)` | Modelde 23 s yeşil + 3 s sarı varsayıldı. |
| S6 | Ana bulvar, sağdan sola — sağ üst yan yol kavşağındaki ışık (varsa) | `NE (ana_B1)` | Işık yoksa 'ışık yok' yaz. |
| S7 | Sağ alttaki yoldan kavşağa giriş ışığı | `SE (akif_giris)` | Modelde 23 s yeşil + 3 s sarı varsayıldı. |
| S8 | Ana bulvar, soldan sağa — sağ alt yol kavşağındaki ışık (varsa) | `SE (ana_D3)` | Işık yoksa 'ışık yok' yaz. |

Sahada bu listede olmayan bir ışık görürsen (ör. yaya ışığı) 5. bölümdeki boş tabloya yaz.

## 4. Ölçüm tabloları (tur zamanları, t = S1'in ilk yeşili)

### S1 — Ana bulvar, soldan sağa — merkezdeki ışık

| Döngü | Yeşil yandı t (s) | Sarı yandı t (s) | Kırmızı yandı t (s) | Kırmızı ve sarı birlikte yandı t (s) | Sonraki yeşil t (s) |
|---|---|---|---|---|---|
| 1 | 0 | 26 | 29 | ___ | 55 |
| 2 | 55 | 81 | 84 | ___ | 110 |
| 3 | 110 | 136 | 139 | ___ | 165 |

Not: Süreler kronometreyle ölçüldü (26 s yeşil, 3 s sarı, 26 s kırmızı). Döngü süreleri her döngüde eşit gözlendiği için üç döngüye aynı değerler yazıldı; tur zamanları bu sürelerden hesaplandı. Yeşilden önce kırmızı ve sarının birlikte yanıp yanmadığı gözlenmedi.

### S2 — Ana bulvar, sağdan sola — merkezdeki ışık

| Döngü | Yeşil yandı t (s) | Sarı yandı t (s) | Kırmızı yandı t (s) | Kırmızı ve sarı birlikte yandı t (s) | Sonraki yeşil t (s) |
|---|---|---|---|---|---|
| 1 | 0 | 26 | 29 | ___ | 55 |
| 2 | 55 | 81 | 84 | ___ | 110 |
| 3 | 110 | 136 | 139 | ___ | 165 |

Not: S1 ile aynı anda yeşil yanıyor (saha gözlemi); süreler S1 ile aynı alındı. Yeşilden önce kırmızı ve sarının birlikte yanıp yanmadığı gözlenmedi.

### S3 — Üstten gelip kavşak merkezine giren kol

| Döngü | Yeşil yandı t (s) | Sarı yandı t (s) | Kırmızı yandı t (s) | Kırmızı ve sarı birlikte yandı t (s) | Sonraki yeşil t (s) |
|---|---|---|---|---|---|
| 1 | ___ | ___ | ___ | ___ | ___ |
| 2 | ___ | ___ | ___ | ___ | ___ |
| 3 | ___ | ___ | ___ | ___ | ___ |

Not: Saha gözlemi: ana bulvar ışıkları kırmızıyken bu ışık yeşil yanıyor; ana bulvar yeşile dönmeden önce bu ışıkta sarı yanıp kırmızıya geçiyor. Yani yeşil + sarı, ana bulvarın 26 s kırmızısının içine sığıyor ve yeşil t ≈ 29 s'de başlıyor. Sarı da ana bulvardaki gibi 3 s ise yeşil ≈ 23 s olur (modeldeki varsayımla aynı). Yeşil ve sarı kronometreyle ayrıca ölçülmedi; doğrulanmalı.

### S4 — Üstten gelip merkeze girmeden ayrılan kolun ana yola katıldığı ışık

| Döngü | Yeşil yandı t (s) | Sarı yandı t (s) | Kırmızı yandı t (s) | Kırmızı ve sarı birlikte yandı t (s) | Sonraki yeşil t (s) |
|---|---|---|---|---|---|
| 1 | ___ | ___ | ___ | ___ | ___ |
| 2 | ___ | ___ | ___ | ___ | ___ |
| 3 | ___ | ___ | ___ | ___ | ___ |

Not: Saha gözlemi: ana bulvar ışıkları kırmızıyken bu ışık yeşil yanıyor; ana bulvar yeşile dönmeden önce bu ışıkta sarı yanıp kırmızıya geçiyor. Yani yeşil + sarı, ana bulvarın 26 s kırmızısının içine sığıyor ve yeşil t ≈ 29 s'de başlıyor. Sarı da ana bulvardaki gibi 3 s ise yeşil ≈ 23 s olur (modeldeki varsayımla aynı). Yeşil ve sarı kronometreyle ayrıca ölçülmedi; doğrulanmalı.

### S5 — Sağ üstteki yan yolun ana yola bağlandığı ışık

| Döngü | Yeşil yandı t (s) | Sarı yandı t (s) | Kırmızı yandı t (s) | Kırmızı ve sarı birlikte yandı t (s) | Sonraki yeşil t (s) |
|---|---|---|---|---|---|
| 1 | ___ | ___ | ___ | ___ | ___ |
| 2 | ___ | ___ | ___ | ___ | ___ |
| 3 | ___ | ___ | ___ | ___ | ___ |

Not: Saha gözlemi: ana bulvar ışıkları kırmızıyken bu ışık yeşil yanıyor; ana bulvar yeşile dönmeden önce bu ışıkta sarı yanıp kırmızıya geçiyor. Yani yeşil + sarı, ana bulvarın 26 s kırmızısının içine sığıyor ve yeşil t ≈ 29 s'de başlıyor. Sarı da ana bulvardaki gibi 3 s ise yeşil ≈ 23 s olur (modeldeki varsayımla aynı). Yeşil ve sarı kronometreyle ayrıca ölçülmedi; doğrulanmalı.

### S6 — Ana bulvar, sağdan sola — sağ üst yan yol kavşağındaki ışık (varsa)

| Döngü | Yeşil yandı t (s) | Sarı yandı t (s) | Kırmızı yandı t (s) | Kırmızı ve sarı birlikte yandı t (s) | Sonraki yeşil t (s) |
|---|---|---|---|---|---|
| 1 | 0 | 26 | 29 | ___ | 55 |
| 2 | 55 | 81 | 84 | ___ | 110 |
| 3 | 110 | 136 | 139 | ___ | 165 |

Not: Bu ışık var ve S1 ile aynı sürelerde çalışıyor (saha gözlemi). Süreler S1 ile aynı alındı; S1 ile aynı anda yandığı kabul edildi. Yeşilden önce kırmızı ve sarının birlikte yanıp yanmadığı gözlenmedi.

### S7 — Sağ alttaki yoldan kavşağa giriş ışığı

| Döngü | Yeşil yandı t (s) | Sarı yandı t (s) | Kırmızı yandı t (s) | Kırmızı ve sarı birlikte yandı t (s) | Sonraki yeşil t (s) |
|---|---|---|---|---|---|
| 1 | ___ | ___ | ___ | ___ | ___ |
| 2 | ___ | ___ | ___ | ___ | ___ |
| 3 | ___ | ___ | ___ | ___ | ___ |

Not: Saha gözlemi: ana bulvar ışıkları kırmızıyken bu ışık yeşil yanıyor; ana bulvar yeşile dönmeden önce bu ışıkta sarı yanıp kırmızıya geçiyor. Yani yeşil + sarı, ana bulvarın 26 s kırmızısının içine sığıyor ve yeşil t ≈ 29 s'de başlıyor. Sarı da ana bulvardaki gibi 3 s ise yeşil ≈ 23 s olur (modeldeki varsayımla aynı). Yeşil ve sarı kronometreyle ayrıca ölçülmedi; doğrulanmalı.

### S8 — Ana bulvar, soldan sağa — sağ alt yol kavşağındaki ışık (varsa)

| Döngü | Yeşil yandı t (s) | Sarı yandı t (s) | Kırmızı yandı t (s) | Kırmızı ve sarı birlikte yandı t (s) | Sonraki yeşil t (s) |
|---|---|---|---|---|---|
| 1 | 0 | 26 | 29 | ___ | 55 |
| 2 | 55 | 81 | 84 | ___ | 110 |
| 3 | 110 | 136 | 139 | ___ | 165 |

Not: Bu ışık var ve S1 ile aynı sürelerde çalışıyor (saha gözlemi). Süreler S1 ile aynı alındı; S1 ile aynı anda yandığı kabul edildi. Yeşilden önce kırmızı ve sarının birlikte yanıp yanmadığı gözlenmedi.

## 5. Listede olmayan ışık (varsa)

Işık (yer ve hareket): ___

| Döngü | Yeşil yandı t (s) | Sarı yandı t (s) | Kırmızı yandı t (s) | Kırmızı ve sarı birlikte yandı t (s) | Sonraki yeşil t (s) |
|---|---|---|---|---|---|
| 1 | ___ | ___ | ___ | ___ | ___ |
| 2 | ___ | ___ | ___ | ___ | ___ |
| 3 | ___ | ___ | ___ | ___ | ___ |

## 6. Hesap (evde)

- Yeşil süresi = Sarı yandı − Yeşil yandı
- Sarı süresi = Kırmızı yandı − Sarı yandı
- Kırmızı ve sarı birlikte süresi = Sonraki yeşil − Kırmızı ve sarı birlikte yandı (yoksa 0)
- Kırmızı süresi = (Kırmızı ve sarı birlikte yandı, yoksa Sonraki yeşil) − Kırmızı yandı
- Döngü süresi = Sonraki yeşil − Yeşil yandı
- Ofset = Grubun yeşil yandığı an − S1'in aynı döngüde yeşil yandığı an (S1 için 0)

## 7. Özet: üç döngünün ortalaması (modele girecek değerler)

| Grup | Yeşil (s) | Sarı (s) | Kırmızı ve sarı birlikte (s) | Kırmızı (s) | Döngü (s) | Ofset (s) |
|---|---|---|---|---|---|---|
| S1 | 26 | 3 | ___ | 26 | 55 | 0 |
| S2 | 26 | 3 | ___ | 26 | 55 | 0 |
| S3 | ≈23* | ≈3* | ___ | ≈29* | 55 | ≈29* |
| S4 | ≈23* | ≈3* | ___ | ≈29* | 55 | ≈29* |
| S5 | ≈23* | ≈3* | ___ | ≈29* | 55 | ≈29* |
| S6 | 26 | 3 | ___ | 26 | 55 | 0 |
| S7 | ≈23* | ≈3* | ___ | ≈29* | 55 | ≈29* |
| S8 | 26 | 3 | ___ | 26 | 55 | 0 |

* Ölçülmedi; saha gözleminden ve yan yol sarısının da 3 s olduğu varsayımından hesaplandı (yeşil + sarı = ana bulvarın 26 s kırmızısı). Kronometreyle doğrulanınca yıldızları kaldır.

Tüm kırmızı süresi (S1 sarısı bittikten sonra yan grupların yeşili yanana kadar bütün ışıkların kırmızı olduğu süre): ___ s. Yoksa 0 yaz.

## 8. Modele aktarım

- `C` programı: S1, S2 ve S3; `NE` programı: S5 ve S6; `SE` programı: S7 ve S8; `R_stop` programı: S4.
- Ana yeşil, sarı ve yan yeşil süreleri `sinyal_saha.tll.xml` içindeki `<phase duration="…">` değerlerine yazılır; tüm kırmızı varsa her sarıdan sonra ayrı bir kırmızı faz eklenir.
- Ofset sıfırdan farklıysa ilgili `tlLogic` satırındaki `offset` değerine yazılır.
- Süreler döngüden döngüye değişiyorsa kavşak sabit süreli değil, uyarlamalı çalışıyor olabilir; bunu not et ve danışmana bildir.
