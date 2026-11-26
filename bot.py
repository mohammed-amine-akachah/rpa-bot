import logging
import pandas as pd
import time
import pyautogui
import pyperclip
import smtplib
from email.mime.text import MIMEText
from getpass import getpass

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
    time.sleep(0.5)
    pyautogui.press("tab")
    pyautogui.press("enter")
    time.sleep(1)
    pyautogui.press("tab")
    pyautogui.press("enter")
    time.sleep(1.5)
    pyautogui.press("tab")
    pyautogui.press("tab")
    pyautogui.press("tab")
def send_email(server, sender, to, nom, message):
    msg = MIMEText(str(message), "plain", "utf-8")
    msg["Subject"] = f"Confirmation - {nom}"
    msg["From"] = sender
    msg["To"] = to
    server.send_message(msg)
    logging.info("Email sent to %s", to)

sender = input("Gmail sender: ")
password = getpass("App password: ")

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender, password)
    time.sleep(8)
    for index, row in df.iterrows():
        logging.info("Row %d/%d: %s", index + 1, len(df), row["Nom"])
        logging.info("Reload the form and click the Nom field: starting in 8 seconds")
        time.sleep(1)
        fill_form(row["Nom"], row["Email"], row["Message"])
        send_email(server, sender, row["Email"], row["Nom"], row["Message"])
        time.sleep(1)

logging.info("Done")