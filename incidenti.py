import pandas as pd
import sqlite3

# 1. Legge il CSV (metti il nome esatto del tuo file)
df = pd.read_csv('_06082024065320.csv', sep=';')

# 2. Mette i dati nel database SQLite
conn = sqlite3.connect('sinistri.db')
df.to_sql('sinistri', conn, if_exists='replace', index=False)

# 3. Query semplicissima: conta gli incidenti per tipo
query = "SELECT Tipo, COUNT(*) AS totale FROM sinistri GROUP BY Tipo;"

# 4. Esegue la query e salva il risultato in CSV
risultato = pd.read_sql_query(query, conn)
risultato.to_csv('incidenti_per_tipo.csv', index=False)

conn.close()
print("Fatto!")