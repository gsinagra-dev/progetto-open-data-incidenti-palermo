# Analisi Sinistri Stradali – Palermo 2023

Progetto di analisi dati sui sinistri stradali avvenuti nel Comune di Palermo nel corso del 2023 (**3.124 incidenti registrati**), sviluppato con **Python**, **SQL (SQLite)** e **Power BI**.

## Obiettivo del progetto
Esplorare la distribuzione degli incidenti stradali a Palermo per **tipologia**, **andamento mensile** e **localizzazione geografica**, trasformando il dataset grezzo in una dashboard interattiva e leggibile.

## Strumenti utilizzati
* **Python (`pandas`, `sqlite3`)**: caricamento del dataset CSV e creazione del database relazionale SQLite (`sinistri.db`).
* **SQL (SQLite)**: estrazione e aggregazione dei dati per tipologia di incidente ed esportazione dei risultati in CSV (`incidenti_per_tipo.csv`).
* **Power BI Desktop**: creazione della dashboard interattiva con grafici e mappa geografica.
* **Git & GitHub**: versionamento e pubblicazione del progetto.

## Struttura della repository
* `sinistri.db` – Database SQLite contenente il dataset completo.
* `incidenti_per_tipo.csv` – Tabella riepilogativa estratta via SQL.
* `visualizzazione powerbi.pbix` – File di progetto Power BI.
* `Screenshot dashboardpb.png` – Anteprima della dashboard finale.

## Legenda tipologie di incidente
| Sigla | Significato | Totale |
| :--- | :--- | ---: |
| **F** | Incidente con **Feriti** | 1.861 |
| **C** | Incidente con soli danni a **Cose** | 1.189 |
| **R** | Incidente con prognosi **Riservata** | 50 |
| **M** | Incidente **Mortale** | 24 |

## Anteprima Dashboard
La dashboard include:
* **Totale incidenti per tipo** (grafico a colonne)
* **Totale incidenti per mese** (grafico a barre)
* **Distribuzione geografica degli incidenti** (mappa con coordinate `Latitudine` e `Longitudine`)

![Dashboard Power BI](Screenshot%20dashboardpb.png)
