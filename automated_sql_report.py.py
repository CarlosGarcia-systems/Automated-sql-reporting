print("SCRIPT INICIADO")

import pymssql
from twilio.rest import Client


SERVER = "192.168.12.78"
USER = "carlos_BI"
PASSWORD = "YOUR_PASSWORD"
DB = "BD_ESPANA"


SD = "YOUR_ACCOUNT_SID"
TK = "YOUR_TOKEN"
TW_WHATSAPP = "yyyy"
WHATSAPP = "yyyy"

def enviar_whatsapp(msg):
    client = Client(SD, TK)
    client.messages.create(body=msg, from_=TW_WHATSAPP, to=WHATSAPP)


def revisar_query():
    conn = pymssql.connect(server=SERVER, user=USER, password=PASSWORD, database=DB)
    cursor = conn.cursor()
    cursor.execute("""
    select 
sum(case when Fecha_Revision_OP is null then 1 else 0 end) as No_Procesado,
sum(case when Fecha_Revision_OP is not null then 1 else 0 end) as Procesado
from dbo.Operator_Results

    """)
    no_proc, proc = cursor.fetchone()
    conn.close()
    msg = f"""
REPORTE SQL
NO PROCESADO: {no_proc}
PROCESADO: {proc}
"""

    enviar_whatsapp(msg)
    print("Mensaje enviado:", msg)

revisar_query()

print("SCRIPT TERMINADO")