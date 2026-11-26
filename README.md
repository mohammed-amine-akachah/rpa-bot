# rpa-bot

Python RPA bot that reads contacts from an Excel file, fills a web form and sends a personalized email for each row.

## Prerequisites

- Python 3.14
- A web form with 3 fields: name, email, message
- A Gmail account with an app password (2-step verification enabled)
- `contacts.xlsx` with the columns `Nom`, `Email`, `Message`

## Setup

```powershell
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py -m playwright install chromium
```

## Usage

- `bot.py`: fills the form with pyautogui (click the first field when prompted), then sends the emails through Gmail SMTP.
- `selenium_bot.py`: fills and submits the form with Selenium.
- `playwright_bot.py`: fills and submits the form with Playwright.

Set `FORM_URL` in the Selenium and Playwright scripts to your form URL.

## Result

Each row of the Excel file is submitted to the form, and the matching email is sent to the contact.