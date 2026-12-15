import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# Параметры вашей удаленной базы данных PostgreSQL
DB_CONFIG = {
    "host": "37.187.139.87",
    "port": 35919,
    "database": "fh7cba1949de20442fb8484660cc696208",
    "user": "postgres",
    "password": ""
}
