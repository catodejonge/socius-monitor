#!/usr/bin/env python3
"""
Socius Connect kamer-monitor.
 
Logt in op connect.sociuswonen.nl, leest de aanbodpagina en stuurt een melding
zodra er een kamer, hospiteeravond of infoavond beschikbaar komt waarvoor je je
kunt aanmelden. Bedoeld om elke paar minuten te draaien via GitHub Actions.
 
Instellingen komen uit omgevingsvariabelen (GitHub Secrets):
  SOCIUS_USERNAME   verplicht  - je gebruikersnaam/e-mail voor Socius Connect
  SOCIUS_PASSWORD   verplicht  - je wachtwoord
  NTFY_TOPIC        optioneel  - naam van je ntfy-topic (pushmelding op telefoon)
  TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID   optioneel - Telegram-melding
  SMTP_USER + SMTP_PASSWORD + MAIL_TO      optioneel - e-mail via Gmail
  (SMTP_HOST / SMTP_PORT optioneel, standaard smtp.gmail.com:465)
 
Voor lokaal testen:  python monitor.py --test-file pagina.html
Testmelding sturen:  python monitor.py --test-notify
"""
 
import argparse
import hashlib
import json
import os
import re
import smtplib
import sys
from email.mime.text import MIMEText
from pathlib import Path
 
import requests
from bs4 import BeautifulSoup
