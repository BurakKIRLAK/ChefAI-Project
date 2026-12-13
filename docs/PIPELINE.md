# ChefAI - Data Pipeline Yonergesi

Bu dosya, ham gorselden egitime hazir veri setine kadar olan adimlari
sirasiyla gosterir. Her adimi sirayla calistir.

---

## On Kosul

Proje koku: `~/Masaustu/MLOps_Project`
Poetry aktif olmali: `poetry --version`
Veri konumu: `data/raw/` (30 sinif, hedef 200 gorsel/sinif)

Kontrol:

    poetry run python -m src.data.10_status

---

## ADIM 1: Gorsel Indirme (Opsiyonel)

Script : `src/data/01_download.py`
Amac   : Eksik siniflari hedefe tamamlar.

    poetry run python -m src.data.01_download

---

## ADIM 2: Bozuk ve Kucuk Gorselleri Sil

Script : `src/data/02_filter_broken.py`
Amac   : Bozuk, acilamayan veya 200x200'den kucuk gorselleri `data/raw/` icinden kalici olarak siler.

    poetry run python -m src.data.02_filter_broken --dry-run
    poetry run python -m src.data.02_filter_broken

---

## ADIM 3: Duplicate (Ayni) Gorselleri Sil

Script : `src/data/03_deduplicate.py`
Amac   : MD5 piksel hash karsilastirmasi ile birebir ayni gorselleri siler.

    poetry run python -m src.data.03_deduplicate

---

## ADIM 4: Fazlaliklari Extradata'ya Tasi

Script : `src/data/04_trim.py`
Amac   : Her sinifta 200'den fazla gorsel varsa, fazlasini `data/extradata/` altina tasir.

    poetry run python -m src.data.04_trim

Geri almak icin:

    poetry run python -m src.data.11_manage restore extra

---

## ADIM 5: Yeniden Numaralandirma ve Durum Kontrolu

Script : `src/data/07_renumber.py`, `src/data/10_status.py`
Amac   : `data/raw/` gorsellerini 000001.. formatina cevirir ve guncel durumu raporlar.

    poetry run python -m src.data.07_renumber --raw-only
    poetry run python -m src.data.10_status

---

## ADIM 6: Train / Val / Test Bolumu

Script : `src/data/06_split.py`
Amac   : `data/raw/` icindeki gorselleri %25/%25/%50 oraninda `data/processed/{train,val,test}/<sinif>/` altina kopyalar.

    poetry run python -m src.data.06_split

Beklenen (30 sinif x 200 gorsel):
- train : 1500
- val   : 1500
- test  : 3000
- TOPLAM: 6000

---

## ADIM 7: DVC ile Versiyonlama

    poetry run dvc add data/raw
    poetry run dvc add data/processed
    git add data/*.dvc data/.gitignore
    git commit -m "Add dataset to DVC"

---

## Ozet Tablo

| #  | Script                   | Amac                        | Cikti              |
| -- | ------------------------ | --------------------------- | ------------------ |
| 01 | `01_download.py`         | Eksik gorselleri indir      | `data/raw/`        |
| 02 | `02_filter_broken.py`    | Bozuk/kucuk sil             | (silinir)          |
| 03 | `03_deduplicate.py`      | Duplicate sil               | (silinir)          |
| 04 | `04_trim.py`             | Fazlaliklari tasi           | `data/extradata/`  |
| 06 | `06_split.py`            | Train/val/test bol          | `data/processed/`  |
| 07 | `07_renumber.py`         | `000001...` numaralandir    | `raw/` & `proc/`   |
| 10 | `10_status.py`           | Durum ve disk raporu        | (ekran)            |
| 11 | `11_manage.py`           | Geri alma / temizlik CLI    | `raw/` / temizlik  |
