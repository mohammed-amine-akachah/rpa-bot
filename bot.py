import logging
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

df = pd.read_excel("contacts.xlsx")
logging.info("%d rows loaded", len(df))
print(df.head())