import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()

# port: 59356
# hostname: centerbeam.proxy.rlwy.net
# user: root
# password: niZZKBtVchrdhWTgjhoTVILgFVFMTWce
conexaoBanco = mysql.connector.connect(
   host="centerbeam.proxy.rlwy.net",
   user="root",
   password="niZZKBtVchrdhWTgjhoTVILgFVFMTWce",
   database="AntonioRPG",
   port=int(os.getenv("DATABASE_PORT"))
)