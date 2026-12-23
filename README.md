# 🚦 Analisi Incidenti Stradali a Palermo (Open Data)

Progetto di data analysis e data visualization sugli incidenti stradali avvenuti nel Comune di Palermo nell'anno 2023, realizzato a partire da dataset Open Data in formato CSV e presentato tramite dashboard interattiva su **Power BI Desktop**.

## 🎯 Obiettivi del progetto
- Analizzare la distribuzione degli incidenti per **tipologia** (`F`, `C`, `R`, `M`) e l'**andamento mensile**.
- Individuare le **zone e gli assi stradali più critici** di Palermo attraverso l'analisi geospaziale.
- Offrire uno strumento interattivo che permetta di passare dalla visione d'insieme alla **consultazione puntuale** della singola strada su Google Street View.
- Gestire e documentare le **anomalie di geolocalizzazione** presenti nei dati grezzi.

## 🛠️ Strumenti e tecnologie
- **Power BI Desktop** (modellazione, dashboarding, Azure Maps)
- **DAX** (colonne calcolate e URL dinamici)
- **Power Query** (esplorazione e pulizia dati)
- **Git & GitHub** (versionamento del progetto)

## 📊 Funzionalità principali della Dashboard (`visualizzazione powerbi.pbix`)
- **Distribuzione per tipologia:** grafico a colonne per confrontare il volume di incidenti in base alla gravità/tipologia (`F` con feriti, `C` solo danni a cose, `R` prognosi riservata, `M` mortale).
- **Andamento mensile:** grafico a barre orizzontali per osservare la stagionalità e i picchi di sinistri durante l'anno.
- **Mappa termica (Heatmap) su Palermo:** visualizzazione su *Azure Maps* che evidenzia le aree con la maggiore concentrazione di incidenti senza sovrapposizione di singoli punti.
- **Dettaglio incidenti con link Street View:** tabella interattiva arricchita da una colonna calcolata in **DAX** che genera dinamicamente l'URL di Google Street View dalle coordinate geografiche di ogni record, visualizzato come **icona URL cliccabile**.

### Formula DAX utilizzata per Street View
```dax
Street View = "[https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=)" & FORMAT('_06082024065320'[Latitudine], "0.000000", "en-US") & "," & FORMAT('_06082024065320'[Longitudine], "0.000000", "en-US")

![Anteprima Dashboard Power BI](ScreenshotBI.png)
