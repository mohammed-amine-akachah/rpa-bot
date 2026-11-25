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


#row = df.iloc[0]
#logging.info("Click the Nom field of the form now: starting in 5 seconds")
#time.sleep(5)
#fill_form(row["Nom"], row["Email"], row["Message"])
#logging.info("Form filled for %s", row["Nom"])

def send_email(server, sender, to, nom, message):
    msg = MIMEText(str(message), "plain", "utf-8")
    msg["Subject"] = f"Confirmation - {nom}"
    msg["From"] = sender
    msg["To"] = to
    server.send_message(msg)
    logging.info("Email sent to %s", to)


sender = input("Gmail sender: ")
password = getpass("App password: ")
row = df.iloc[0]
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender, password)
    send_email(server, sender, row["Email"], row["Nom"], row["Message"])