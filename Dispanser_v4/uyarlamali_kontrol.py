"""
Dispanser Kavşağı - sabit süreli ve bulanık mantıklı uyarlamalı sinyal karşılaştırması (SUMO + TraCI).

Kullanım (Windows PowerShell, bu klasörün içinde):
    py uyarlamali_kontrol.py                 # 5 tohum, %100 ve %70 talep, iki yöntem
    py uyarlamali_kontrol.py --gui --mod bulanik --tohum 1 --olcek 0.7   # SUMO-GUI'de izle (bulanik_gui_calistir.bat)

Gereken: SUMO 1.28.0 kurulu, SUMO_HOME ortam değişkeni tanımlı (kurulum bunu yapar),
         `py -m pip install traci sumolib` (veya SUMO_HOME/tools yolu).

Tasarım (öğrenci katkısı):
  - Ana bulvarın iki yönü eşzamanlı (sahada gözlendiği gibi): 4 ışık (C, NE, SE, R_stop) aynı fazda.
  - Faz sırası: ana yeşil -> ana sarı (3 s) -> yan yeşil -> yan sarı (3 s).
  - Sabit plan: sahada ölçülen 26 s ana yeşil; yan 23 s (VARSAYIM, ölçülmedi).
  - Bulanık kontrolcü: yeşil, en az süreden sonra her saniye şu iki girişe bakarak uzatılır ya da bitirilir:
        Qg = yeşil alan yaklaşımdaki şerit başına araç sayısı (yaklaşan + bekleyen)
        Qr = kırmızıda bekleyen yaklaşımdaki şerit başına duran araç sayısı
    Üçgen üyelik fonksiyonları (Az/Orta/Çok) + 9 kurallı tablo + ağırlıklı ortalama ile
    "uzat" derecesi (0..1) hesaplanır; 0.5 altında ya da en çok yeşile ulaşınca faz biter.
"""
import argparse
import os
import statistics as st
import sys
import xml.etree.ElementTree as ET

if "SUMO_HOME" in os.environ:
    sys.path.append(os.path.join(os.environ["SUMO_HOME"], "tools"))
import traci  # noqa: E402

KLASOR = os.path.dirname(os.path.abspath(__file__))
TLS = ["C", "NE", "SE", "R_stop"]
# saha programındaki faz indeksleri: 0 ana yeşil, 1 ana sarı, 2 yan yeşil, 3 yan sarı
# R_stop programı: 0 kırmızı (29 s), 1 yeşil, 2 sarı
RSTOP_FAZ = {0: 0, 1: 0, 2: 1, 3: 2}

ANA_SERITLER = ["ana_D1_1", "ana_D1_2", "ana_D2_1", "ana_D2_2",
                "ana_B1_1", "ana_B1_2", "ana_B2_1", "ana_B2_2"]
YAN_SERITLER = ["pehlivanli_giris_0", "pehlivanli_merkez_0",
                "hamit_giris_0", "akif_giris_0", "sag_ayrilma_0"]
SARI = 3
SABIT = {"ana": 26, "yan": 23}            # s
SINIR = {"ana": (10, 50), "yan": (8, 40)}  # (en az, en çok) yeşil, s  [tasarım parametresi]


# ---------------- bulanık mantık ----------------
def ucgen(x, a, b, c):
    if x <= a or x >= c:
        return 1.0 if (x <= a and a == b) or (x >= c and b == c) else 0.0
    return (x - a) / (b - a) if x < b else (c - x) / (c - b)


def uyelik(x):
    """Şerit başına araç sayısı -> (Az, Orta, Çok)"""
    return (ucgen(x, 0, 0, 4), ucgen(x, 2, 5, 8), ucgen(x, 6, 10, 10) if x < 10 else 1.0)


# kural tablosu: KURAL[Qg][Qr] = uzatma çıktısı (1 uzat, 0 bitir)
KURAL = [
    # Qr:  Az   Orta  Çok
    [0.0, 0.0, 0.0],   # Qg Az   -> bitir
    [1.0, 1.0, 0.0],   # Qg Orta -> kırmızıda kuyruk çoksa bitir
    [1.0, 1.0, 0.6],   # Qg Çok  -> uzat (kırmızı da çoksa zayıf uzat)
]


def uzatma_derecesi(qg, qr):
    mg, mr = uyelik(qg), uyelik(qr)
    pay = payda = 0.0
    for i in range(3):
        for j in range(3):
            w = min(mg[i], mr[j])
            pay += w * KURAL[i][j]
            payda += w
    return pay / payda if payda > 0 else 0.0


# ---------------- ölçüm yardımcıları ----------------
def seritte_arac(seritler):
    return sum(traci.lane.getLastStepVehicleNumber(l) for l in seritler) / len(seritler)


def seritte_duran(seritler):
    return sum(traci.lane.getLastStepHaltingNumber(l) for l in seritler) / len(seritler)


def faz_ayarla(faz, sure):
    for t in TLS:
        f = RSTOP_FAZ[faz] if t == "R_stop" else faz
        traci.trafficlight.setPhase(t, f)
        traci.trafficlight.setPhaseDuration(t, sure)


# ---------------- tek çalıştırma ----------------
def calistir(mod, tohum, olcek, gui=False, bitis=3600, temizleme=1800, emisyon=False):
    cikti = os.path.join(KLASOR, "sonuclar", f"{mod}_o{int(olcek*100)}_t{tohum}")
    os.makedirs(cikti, exist_ok=True)
    ikili = "sumo-gui" if gui else "sumo"
    if "SUMO_HOME" in os.environ:
        ikili = os.path.join(os.environ["SUMO_HOME"], "bin", ikili)
    traci.start([ikili, "-c", os.path.join(KLASOR, "saha.sumocfg"),
                 "--seed", str(tohum), "--scale", str(olcek),
                 "--end", str(bitis + temizleme),
                 "--tripinfo-output", os.path.join(cikti, "trip.xml"),
                 "--edgedata-output", os.path.join(cikti, "kenar.xml"),
                 "--no-step-log", "true", "--duration-log.disable", "true"]
                + (["--device.emissions.probability", "1"] if emisyon else [])
                + (["--gui-settings-file", os.path.join(KLASOR, f"gorunum_{mod}.xml"), "--start"]
                   if gui and os.path.exists(os.path.join(KLASOR, f"gorunum_{mod}.xml")) else []))
    faz, faz_bas = 0, 0.0
    faz_ayarla(0, 10000)
    kuyruk = []
    while traci.simulation.getMinExpectedNumber() > 0 and traci.simulation.getTime() < bitis + temizleme:
        traci.simulationStep()
        t = traci.simulation.getTime()
        gecen = t - faz_bas
        if t <= bitis:
            kuyruk.append(sum(traci.lane.getLastStepHaltingNumber(l) for l in ANA_SERITLER + YAN_SERITLER))
        yeni = None
        if faz in (1, 3):
            if gecen >= SARI:
                yeni = (faz + 1) % 4
        else:
            grup = "ana" if faz == 0 else "yan"
            enaz, encok = SINIR[grup]
            if mod == "sabit":
                if gecen >= SABIT[grup]:
                    yeni = faz + 1
            else:
                if gecen >= encok:
                    yeni = faz + 1
                elif gecen >= enaz:
                    yesil, kirmizi = (ANA_SERITLER, YAN_SERITLER) if grup == "ana" else (YAN_SERITLER, ANA_SERITLER)
                    if uzatma_derecesi(seritte_arac(yesil), seritte_duran(kirmizi)) < 0.5:
                        yeni = faz + 1
        if yeni is not None:
            faz, faz_bas = yeni, t
            faz_ayarla(faz, 10000)
    bekleyen = traci.simulation.getMinExpectedNumber()
    traci.close()
    with open(os.path.join(cikti, "kuyruk.csv"), "w", encoding="utf-8") as f:
        f.write("zaman_s,duran_arac\n" + "".join(f"{i+1},{q}\n" for i, q in enumerate(kuyruk)))

    gecikme, co2 = [], []
    for tr in ET.parse(os.path.join(cikti, "trip.xml")).getroot().iter("tripinfo"):
        if float(tr.get("depart")) <= bitis:
            gecikme.append(float(tr.get("timeLoss")) + float(tr.get("departDelay")))
            em = tr.find("emissions")
            if em is not None:
                co2.append(float(em.get("CO2_abs")) / 1000.0)  # mg -> g
    return {"gecikme": st.mean(gecikme) if gecikme else float("nan"),
            "tamamlanan": len(gecikme),
            "kuyruk": st.mean(kuyruk), "kuyruk_max": max(kuyruk),
            "bitmeyen": bekleyen,
            "co2_g_arac": st.mean(co2) if co2 else float("nan")}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--mod", choices=["sabit", "bulanik", "ikisi"], default="ikisi")
    p.add_argument("--tohum", type=int, nargs="*", default=[1, 2, 3, 4, 5])
    p.add_argument("--olcek", type=float, nargs="*", default=[1.0, 0.7])
    p.add_argument("--gui", action="store_true")
    p.add_argument("--emisyon", action="store_true", help="CO2 emisyonunu da hesapla (karsilastirma_emisyon.csv)")
    a = p.parse_args()
    modlar = ["sabit", "bulanik"] if a.mod == "ikisi" else [a.mod]
    satirlar = ["olcek,mod,tohum,gecikme_s_arac,tamamlanan_arac,ort_kuyruk_arac,max_kuyruk_arac,bitmeyen_arac"
                + (",co2_g_arac" if a.emisyon else "")]
    ozet = {}
    for o in a.olcek:
        for m in modlar:
            for s in a.tohum:
                r = calistir(m, s, o, a.gui, emisyon=a.emisyon)
                satirlar.append(f"{o},{m},{s},{r['gecikme']:.1f},{r['tamamlanan']},{r['kuyruk']:.1f},{r['kuyruk_max']},{r['bitmeyen']}"
                                + (f",{r['co2_g_arac']:.1f}" if a.emisyon else ""))
                ozet.setdefault((o, m), []).append(r)
                print(satirlar[-1], flush=True)
    ad = "karsilastirma_emisyon.csv" if a.emisyon else "karsilastirma.csv"
    if a.gui:  # GUI denemesi tam karsilastirma dosyasinin uzerine yazmasin
        ad = ad.replace(".csv", "_gui.csv")
    with open(os.path.join(KLASOR, "sonuclar", ad), "w", encoding="utf-8") as f:
        f.write("\n".join(satirlar) + "\n")
    print("\nOZET (tohum ortalamasi)")
    for o in a.olcek:
        r = {m: ozet[(o, m)] for m in modlar}
        for m in modlar:
            g = st.mean(x["gecikme"] for x in r[m]); q = st.mean(x["kuyruk"] for x in r[m])
            ek = f", CO2 {st.mean(x['co2_g_arac'] for x in r[m]):6.1f} g/arac" if a.emisyon else ""
            print(f"  talep %{int(o*100)} {m:8s}: gecikme {g:6.1f} s/arac, ort. kuyruk {q:6.1f} arac{ek}")
        if len(modlar) == 2:
            gs = st.mean(x["gecikme"] for x in r["sabit"]); gb = st.mean(x["gecikme"] for x in r["bulanik"])
            print(f"  talep %{int(o*100)} gecikme farki: %{100*(gs-gb)/gs:.1f} (pozitif = bulanik daha iyi)")


if __name__ == "__main__":
    main()
