import smtplib
from email.message import EmailMessage
import mimetypes

recipient = ""
sender = ""
emailSubject = "Relatório"
body = """
Relatório com os dados de vendas.

Att, bot de e-mail.
"""
password = ""
arquive = ""

msg = EmailMessage()
msg['From'] = recipient
msg['To'] = sender
msg['Subject'] = emailSubject
msg.set_content(body)

mime_type, _ = mimetypes.guess_type(arquive)
mime_type, mime_subtype = mime_type.split('/')

try:
    with open(arquive, "rb") as file:
        msg.add_attachment(file.read(), maintype = mime_type, subtype = mime_subtype, filename = arquive)

except Exception as e:
    print("An error occurred.")
    print(e)

try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as email:
        email.login(recipient, password)
        email.send_message(msg)

except Exception as e:
    print("An error has occurred. Please, try again later.")
    print(e)