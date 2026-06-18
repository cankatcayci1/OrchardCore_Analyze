import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os 

klasor_yolu = os.path.dirname(os.path.abspath(__file__))
cikti_klasoru = os.path.join(klasor_yolu, 'Grafik_Sonuclar')
os.makedirs(cikti_klasoru, exist_ok=True)

sonar_dosyasi = os.path.join(klasor_yolu, 'SonarQube_Verileri.csv')
qmood_dosyasi = os.path.join(klasor_yolu, 'sürümler_arasi_karsilastirma_ozet.csv')

df_sonar = pd.read_csv(sonar_dosyasi)
df_qmood = pd.read_csv(qmood_dosyasi)
df_merged = pd.merge(df_qmood, df_sonar, on='Surum')
df_merged.to_csv(os.path.join(cikti_klasoru, 'Birlestirilmis_Metrikler.csv'), index=False)

sns.set_theme(style="whitegrid")

# --- GRAFİK 1: QMOOD ---
plt.figure(figsize=(12, 6))
metrics = ['Reusability', 'Flexibility', 'Understandability', 'Functionality', 'Extendibility', 'Effectiveness']
for m in metrics:
    sns.lineplot(data=df_merged, x='Surum', y=m, marker='o', label=m)
plt.title('Orchard Core: QMOOD Mimari Kalite Metrikleri Trendi', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig(os.path.join(cikti_klasoru, '1_qmood_trend.png'), dpi=300)
plt.close()

# --- GRAFİK 2: SonarQube ---
fig, ax1 = plt.subplots(figsize=(12, 6))
color1 = '#d62728'
ax1.set_ylabel('Teknik Borç (Gün)', color=color1, fontsize=12, fontweight='bold')
sns.lineplot(data=df_merged, x='Surum', y='Debt', marker='s', color=color1, ax=ax1, label='Teknik Borç')
ax1.tick_params(axis='y', labelcolor=color1)
ax1.tick_params(axis='x', rotation=45)
ax2 = ax1.twinx()  
color2 = '#1f77b4'
ax2.set_ylabel('Code Smells', color=color2, fontsize=12, fontweight='bold')  
sns.lineplot(data=df_merged, x='Surum', y='Code_Smells', marker='^', color=color2, ax=ax2, label='Code Smells')
ax2.tick_params(axis='y', labelcolor=color2)
lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax2.legend(lines + lines2, labels + labels2, loc='upper left')
ax1.get_legend().remove()
plt.title('Orchard Core: SonarQube Teknik Borç ve Code Smell Trendi', fontsize=14, fontweight='bold')
fig.tight_layout()  
plt.savefig(os.path.join(cikti_klasoru, '2_sonarqube_trend.png'), dpi=300)
plt.close()

# --- GRAFİK 3: LOC vs Understandability ---
fig, ax1 = plt.subplots(figsize=(12, 6))
color1 = '#9467bd'
ax1.set_ylabel('Satır Sayısı (LOC)', color=color1, fontsize=12, fontweight='bold')
sns.lineplot(data=df_merged, x='Surum', y='Satir_Sayisi', marker='o', color=color1, ax=ax1, label='Satır Sayısı (LOC)')
ax1.tick_params(axis='y', labelcolor=color1)
ax1.tick_params(axis='x', rotation=45)
ax2 = ax1.twinx()  
color2 = '#ff7f0e'
ax2.set_ylabel('Anlaşılabilirlik', color=color2, fontsize=12, fontweight='bold')  
sns.lineplot(data=df_merged, x='Surum', y='Understandability', marker='d', color=color2, ax=ax2, label='Understandability')
ax2.tick_params(axis='y', labelcolor=color2)
lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax2.legend(lines + lines2, labels + labels2, loc='upper left')
ax1.get_legend().remove()
plt.title('Orchard Core: Kod Büyüklüğü ve Anlaşılabilirlik İlişkisi', fontsize=14, fontweight='bold')
fig.tight_layout()  
plt.savefig(os.path.join(cikti_klasoru, '3_size_vs_understandability.png'), dpi=300)
plt.close()

# --- GRAFİK 4: Korelasyon Isı Haritası ---
plt.figure(figsize=(10, 8))
sayisal_veriler = df_merged.select_dtypes(include=['float64', 'int64'])
korelasyon_matrisi = sayisal_veriler.corr()
sns.heatmap(korelasyon_matrisi, annot=True, cmap='coolwarm', vmin=-1, vmax=1, fmt=".2f", linewidths=.5)
plt.title('Metrikler Arası Korelasyon Haritası (Pearson Correlation)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(cikti_klasoru, '4_korelasyon_isi_haritasi.png'), dpi=300)
plt.close()

print(f"4 GRAFİK VE VERİ SETİ ŞU KLASÖRE KAYDEDİLDİ: {cikti_klasoru}")