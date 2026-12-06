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
