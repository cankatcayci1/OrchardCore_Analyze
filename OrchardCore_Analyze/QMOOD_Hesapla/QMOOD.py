import os
import glob
import pandas as pd

SURUM = "v2.0.0"  # Sürüme göre değişitirilebilir

BUNUN_KLASORU = os.path.dirname(os.path.abspath(__file__))
SONUCLAR_ANA_KLASOR = os.path.abspath(os.path.join(BUNUN_KLASORU, "..", "QMOOD_Sonuclar"))
HEDEF_SURUM_KLASORU = os.path.join(SONUCLAR_ANA_KLASOR, SURUM)

dosya_deseni = os.path.join(HEDEF_SURUM_KLASORU, "*_ClassMetrics.csv")
tum_dosyalar = glob.glob(dosya_deseni)

if not tum_dosyalar:
    print(f"HATA: {HEDEF_SURUM_KLASORU} içinde '_ClassMetrics.csv' bulunamadı!")
    exit()

df_listesi = []
for dosya in tum_dosyalar:
    try:
        df_gecici = pd.read_csv(dosya, on_bad_lines='skip')
        if not df_gecici.empty: 
            df_listesi.append(df_gecici)
    except Exception as e:
        pass

df = pd.concat(df_listesi, ignore_index=True)
df.fillna(0, inplace=True)


# QMOOD HESAPLAMALARI (6 Kalite Niteliği)
df['Reusability'] = (-0.25 * df['Fan-Out']) + (0.25 * df['LCOM']) + (0.5 * df['WMC']) + (0.5 * df['NOM'])
df['Flexibility'] = (0.25 * df['Fan-Out']) + (0.25 * df['LCOM']) + (0.5 * df['NOM']) + (0.5 * df['NC'])
df['Understandability'] = (-0.33 * df['Fan-Out']) + (0.33 * df['LCOM']) - (0.33 * df['WMC']) - (0.33 * df['NOM'])
df['Functionality'] = (0.12 * df['LCOM']) + (0.22 * df['NOM']) + (0.22 * df['WMC']) + (0.22 * df['NOF'])
df['Extendibility'] = (0.5 * df['DIT']) - (0.5 * df['Fan-Out']) + (0.5 * df['NC'])
df['Effectiveness'] = (0.2 * df['DIT']) + (0.2 * df['NOF']) + (0.2 * df['NOM']) - (0.2 * df['Fan-Out'])

reusability_skor = df['Reusability'].mean()
flexibility_skor = df['Flexibility'].mean()
understandability_skor = df['Understandability'].mean()
functionality_skor = df['Functionality'].mean()
extendibility_skor = df['Extendibility'].mean()
effectiveness_skor = df['Effectiveness'].mean()

print(f"\n--- {SURUM} TÜM QMOOD SONUÇLARI ---")
print(f"Reusability: {reusability_skor:.4f} | Flexibility: {flexibility_skor:.4f}")
print(f"Understandability: {understandability_skor:.4f} | Functionality: {functionality_skor:.4f}")
print(f"Extendibility: {extendibility_skor:.4f} | Effectiveness: {effectiveness_skor:.4f}")

detay_dosya_adi = f"{SURUM}_TUM_METRIKLER_BIRLESIM.csv"
df.to_csv(os.path.join(HEDEF_SURUM_KLASORU, detay_dosya_adi), index=False)
print(f"\nDetaylı birleşim dosyası '{detay_dosya_adi}' olarak kaydedildi.")

ozet_veri = {
    "Surum": [SURUM],
    "Satir_Sayisi": [df['LOC'].sum()],
    "Sinif_Sayisi": [len(df)],
    "Reusability": [reusability_skor],
    "Flexibility": [flexibility_skor],
    "Understandability": [understandability_skor],
    "Functionality": [functionality_skor],
    "Extendibility": [extendibility_skor],
    "Effectiveness": [effectiveness_skor]
}
df_ozet = pd.DataFrame(ozet_veri)

ozet_dosya_yolu = os.path.join(SONUCLAR_ANA_KLASOR, "sürümler_arasi_karsilastirma_ozet.csv")
if not os.path.exists(ozet_dosya_yolu):
    df_ozet.to_csv(ozet_dosya_yolu, index=False)
else:
    df_ozet.to_csv(ozet_dosya_yolu, mode='a', header=False, index=False)

print(f"Genel özet dosyasına {SURUM} satırı başarıyla eklendi!")