import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

def get_fgi():
    url = "https://api.alternative.me/fng/"
    res = requests.get(url).json()
    value = res["data"][0]["value"]
    classification = res["data"][0]["value_classification"]
    return f"今日加密市场贪婪指数：{value} ({classification})"

def send_email(msg):
    sender = os.environ["MAIL_USER"]
    password = os.environ["MAIL_PASS"]
    receiver = os.environ["MAIL_TO"]

    message = MIMEMultipart()
    message["From"] = sender
    message["To"] = receiver
    message["Subject"] = "每日加密贪婪指数"

    message.attach(MIMEText(msg, "plain"))

    server = smtplib.SMTP("smtp.gmail.com", 587)  # 如果用QQ/Outlook改一下
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, receiver, message.as_string())
    server.quit()

if __name__ == "__main__":
    fgi = get_fgi()
    send_email(fgi)
