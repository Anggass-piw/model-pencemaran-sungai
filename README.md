# model-pencemaran-sungai

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Lingkungan%20%26%20Sampah-14B8A6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Pemodelan kualitas air sungai: solusi analitik Streeter-Phelps, integrasi numerik ODE BOD-DO dengan sumber pencemar titik, dan profil longitudinal.

![Preview model-pencemaran-sungai](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
