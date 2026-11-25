import logging
import pandas as pd
import time
import pyautogui
import pyperclip

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

df = pd.read_excel("contacts.xlsx")
logging.info("%d rows loaded", len(df))
print(df.head())

def paste(text):
    pyperclip.copy(str(text))
    pyautogui.hotkey("ctrl", "v")


def fill_form(nom, email, message):
    paste(nom)
    pyautogui.press("tab")
    time.sleep(0.5)
    paste(email)
    pyautogui.press("tab")
    time.sleep(0.5)
    paste(message)


row = df.iloc[0]
logging.info("Click the Nom field of the form now: starting in 5 seconds")
time.sleep(5)
fill_form(row["Nom"], row["Email"], row["Message"])
logging.info("Form filled for %s", row["Nom"])

