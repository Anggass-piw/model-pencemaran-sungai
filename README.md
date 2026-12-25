# model-pencemaran-sungai

Pemodelan kualitas air sungai: solusi analitik Streeter-Phelps, integrasi numerik ODE BOD-DO dengan sumber pencemar titik, dan profil longitudinal.

## Struktur Proyek

```
model-pencemaran-sungai/
├── .gitignore
├── requirements.txt
├── configs/
│   ├── discharge_sources.yaml
├── data/
│   ├── river_segments.csv
├── src/
│   ├── bod_do_ode.py
│   ├── plot_profile.py
│   ├── streeter_phelps.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/bod_do_ode.py
python src/plot_profile.py
```

Konfigurasi sungai ada di `configs/discharge_sources.yaml`; grafik di `profil_sungai.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
