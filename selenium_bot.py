import logging
import time

import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By

FORM_URL = "COLLE_ICI_L_URL_DU_FORMULAIRE"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

df = pd.read_excel("contacts.xlsx")
driver = webdriver.Chrome()

for index, row in df.iterrows():
    logging.info("Row %d/%d: %s", index + 1, len(df), row["Nom"])
    driver.get(FORM_URL)
    time.sleep(2)
    fields = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
    fields[0].send_keys(str(row["Nom"]))
    fields[1].send_keys(str(row["Email"]))
    driver.find_element(By.CSS_SELECTOR, "textarea").send_keys(str(row["Message"]))
    time.sleep(1)
    driver.find_element(By.XPATH, "//span[text()='Envoyer']").click()
    time.sleep(2)

driver.quit()
logging.info("Done")