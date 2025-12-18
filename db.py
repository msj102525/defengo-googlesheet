import pymysql
import gspread
from sshtunnel import SSHTunnelForwarder
from oauth2client.service_account import ServiceAccountCredentials
from datetime import timedelta

from config import (
    DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD,
    SSH_HOST, SSH_PORT, SSH_USER, SSH_KEY_PATH,
    SPREADSHEET_ID, SPREADSHEET_SHEET_NAME, SERVICE_ACCOUNT_JSON
)

# =========================
# SSH Tunnel
# =========================
def open_ssh_tunnel():
    return SSHTunnelForwarder(
        (SSH_HOST, SSH_PORT),
        ssh_username=SSH_USER,
        ssh_pkey=SSH_KEY_PATH,
        remote_bind_address=(DB_HOST, DB_PORT)
    )

# =========================
# DB Connection
# =========================
def get_db_conn(tunnel):
    return pymysql.connect(
        host="127.0.0.1",
        port=tunnel.local_bind_port,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )

# =========================
# Google Sheet
# =========================
def get_sheet():
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        SERVICE_ACCOUNT_JSON, scope
    )
    client = gspread.authorize(creds)

    spreadsheet = client.open_by_key(SPREADSHEET_ID)
    return spreadsheet.worksheet(SPREADSHEET_SHEET_NAME)

# =========================
# Utils
# =========================
def daterange(start, end):
    d = start
    while d <= end:
        yield d
        d += timedelta(days=1)
