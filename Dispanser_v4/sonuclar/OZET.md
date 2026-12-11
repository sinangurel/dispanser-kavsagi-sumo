# Sabit süreli ve bulanık mantıklı uyarlamalı sinyal karşılaştırması (ilk sonuç)

Betik: `Dispanser_v4/uyarlamali_kontrol.py` — 6 Aralık 2026, SUMO 1.28.0, 5 tohum (1–5), 1 saat talep + 30 dk boşaltma.
Talep: saha otomobil ortalamaları (%100) ve bunların %70'i. Ağ ve dönüş payları V4 ile aynı (şematik, kalibre edilmedi).

| Talep | Yöntem | Ort. gecikme (s/araç) | Ort. kuyruk (araç) | Süre sonunda ağda kalan araç |
|---|---|---|---|---|
| %70 | Sabit (26/3/23/3 s) | 189.8 | 33.9 | 0–2 |
| %70 | Bulanık uyarlamalı | 144.0 | 29.8 | 0 |
| %100 | Sabit | 541.8 | 60.2 | 424–443 |
| %100 | Bulanık uyarlamalı | 202.3 | 38.3 | 473–520 |

- %70 talepte gecikme **%24.1** azaldı (tohum başına sonuçlar: `karsilastirma.csv`).
- %100 talepte iki yöntemde de araçlar süre içinde boşalmadı; gecikme yalnız yolculuğunu bitiren araçlar üzerinden hesaplandığı için bu satırların farkı (%62.7) **karşılaştırma sonucu olarak kullanılmamalıdır**.
- Bulanık kontrolcü bazı tohumlarda daha yüksek en büyük kuyruk üretti (%70 talepte 81–123 araç, sabitte 59–91): yeşili uzatırken diğer yöndeki kuyruğu büyütebiliyor; ağırlıklar ve en çok yeşil süreleri ayarlanacak.

Gecikme tanımı: araç başına `timeLoss + departDelay` (ağa giriş beklemesi dâhil), yalnız 0–3600 s arasında yola çıkan ve yolculuğunu tamamlayan araçlar.
Kuyruk tanımı: ana ve yan yaklaşım şeritlerinde duran (< 0,1 m/s) araç sayısının 0–3600 s ortalaması.

**Sınırlılık:** Model henüz saha verisiyle kalibre edilmedi (yan kol süreleri, şerit sayıları ve dönüş payları varsayım). Bu sayılar yöntemin çalıştığını gösterir; Dispanser Kavşağı için nihai sonuç değildir.

## İstatistik ve emisyon (%70 talep, 5 tohum; `karsilastirma_emisyon.csv`)

| Ölçüt | Sabit (ort. ± SS) | Bulanık (ort. ± SS) | Değişim | Eşleştirilmiş t-testi p |
|---|---|---|---|---|
| Gecikme (s/araç) | 189,8 ± 31,9 | 144,0 ± 9,4 | −%24,1 | 0,019 (fark için %95 GA 12,4–79,1 s) |
| Ortalama kuyruk (araç) | 33,9 ± 7,3 | 29,8 ± 3,4 | −%12,0 | 0,32 |
| En büyük kuyruk (araç) | 80,4 ± 12,4 | 100,4 ± 18,7 | +%24,9 | 0,13 |
| CO₂ (g/araç) | 218,6 ± 23,0 | 197,2 ± 7,5 | −%9,8 | 0,12 |
| Tamamlanan yolculuk (araç) | 3509,8 ± 40,8 | 3554,6 ± 47,3 | +%1,3 | 0,09 |

- Yalnız gecikmedeki azalma 5 tohumla istatistiksel olarak anlamlı; kuyruk ve CO₂ farkları anlamlı değil.
- Araç başına gecikmenin medyanı 56,8 s'den 44,4 s'ye, %85'lik dilimi 365,8 s'den 272,0 s'ye indi.
- CO₂, SUMO emisyon aygıtıyla hesaplandı (`py uyarlamali_kontrol.py --olcek 0.7 --emisyon`); emisyonlu çalıştırmada gecikme değerleri emisyonsuz çalıştırmayla aynıdır.
