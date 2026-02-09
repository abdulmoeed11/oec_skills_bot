# OEC Course Automation Bot

This bot automates the process of navigating through the Soft Skills training course on the OEC portal.

## Prerequisites

- Python 3.7+ installed.
- Internet connection.

## Installation

1. Open a terminal/command prompt in this folder: `e:\ai learning\oec_skills`
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Install the browser binaries for Playwright:
   ```bash
   python -m playwright install
   ```

## Usage

1. Run the bot:
   ```bash
   python oec_bot.py
   ```
2. Follow the on-screen prompts:
   - Enter your CNIC (e.g., `12345-1234567-1`).
   - Enter your Password.
   - The bot will open a browser window and attempt to log in.
   - If auto-login fails, log in manually.
   - Once explicitly logged in and on the course page, press Enter in the terminal to start the automation loop.

## Features

- **Auto-Login Attempt**: Tries to fill CNIC and Password fields.
- **Auto-Click**: Clicks "Next" and "Mark as completed" button every 15 seconds.
- **Alerts**: Beeps and prints a message if the targeted buttons cannot be found.
- **Safety**: Stops if critical errors are detected.

## Troubleshooting

- If the bot fails to find the login fields, simply fill them manually in the opened browser window and click Login.
- If the bot fails to click "Next", check if the selector needs updating (right-click "Next" -> Inspect -> Copy Selector) and update `oec_bot.py`.
