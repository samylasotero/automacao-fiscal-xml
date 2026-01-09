import os
import zipfile
import smtplib
import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders


DIRETORIO_RAIZ = r"caminho_da_pasta" 

EMAIL_REMETENTE = "seu_email@dominio.com"
SENHA_APP = "XXXX XXXX XXXX XXXX"
EMAIL_CONTADOR = "email_destinatario@dominio.com"

# --- 1. LÓGICA DE DATA E CAMINHO ---
hoje = datetime.date.today()
data_ref = hoje.replace(day=1) - datetime.timedelta(days=1)
ano_pasta = data_ref.strftime('%Y')
mes_pasta = data_ref.strftime('%m')

caminho_final_xml = os.path.join(DIRETORIO_RAIZ, ano_pasta, mes_pasta)

nome_zip = f"XMLs_{mes_pasta}_{ano_pasta}.zip"

# Salva o zip na raiz
caminho_zip = os.path.join(DIRETORIO_RAIZ, nome_zip) 

# Verifica se a pasta existe
if not os.path.exists(caminho_final_xml):
    print(f"ERRO CRÍTICO: A pasta não foi encontrada: {caminho_final_xml}")
    exit()

# --- 2. CRIAÇÃO DO ZIP ---
print(f"Buscando arquivos em: {caminho_final_xml}")
with zipfile.ZipFile(caminho_zip, 'w') as zipf:
    arquivos_encontrados = False
    for root, dirs, files in os.walk(caminho_final_xml):
        for file in files:
            if file.lower().endswith(".xml"):
                zipf.write(os.path.join(root, file), arcname=file)
                arquivos_encontrados = True
    
    if not arquivos_encontrados:
        print("Nenhum XML encontrado na pasta deste mês.")
        zipf.close()
        try:
            os.remove(caminho_zip)
        except:
            pass
        exit()

# --- 3. PREPARAR E-MAIL ---
ASSUNTO = f"Arquivos XML - Período {mes_pasta}/{ano_pasta}"
CORPO_EMAIL = f"Olá,\n\nSeguem os arquivos XML da referentes a data: {mes_pasta}/{ano_pasta}.\n\nAtenciosamente,\nAutomação."

msg = MIMEMultipart()
msg['From'] = EMAIL_REMETENTE
msg['To'] = EMAIL_CONTADOR
msg['Subject'] = ASSUNTO
msg.attach(MIMEText(CORPO_EMAIL, 'plain'))

# --- 4. ANEXAR E ENVIAR ---
attachment = open(caminho_zip, "rb")
part = MIMEBase('application', 'octet-stream')
part.set_payload((attachment).read())
encoders.encode_base64(part)
part.add_header('Content-Disposition', f"attachment; filename= {nome_zip}")
msg.attach(part)

print("Enviando e-mail para o contador...")
try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(EMAIL_REMETENTE, SENHA_APP)
    text = msg.as_string()
    server.sendmail(EMAIL_REMETENTE, EMAIL_CONTADOR, text)
    server.quit()
    print("Sucesso! E-mail enviado.")
except Exception as e:
    print(f"Falha no envio: {e}")

attachment.close()
try:
    os.remove(caminho_zip)
except:
    pass