import logging
import time

import pandas as pd
from playwright.sync_api import sync_playwright

FORM_URL = "https://forms.gle/bYnDDC3tnHmd6rQc9"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

df = pd.read_excel("contacts.xlsx")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    for index, row in df.iterrows():
        logging.info("Row %d/%d: %s", index + 1, len(df), row["Nom"])
        page.goto(FORM_URL)
        fields = page.locator('input[type="text"]')
        fields.nth(0).fill(str(row["Nom"]))
        fields.nth(1).fill(str(row["Email"]))
        page.locator("textarea").fill(str(row["Message"]))
        time.sleep(1)
        page.get_by_role("button", name="Envoyer").click()
        time.sleep(2)
    browser.close()

logging.info("Done")