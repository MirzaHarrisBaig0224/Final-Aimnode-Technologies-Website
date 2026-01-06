import smtplib
from email.mime.text import MIMEText

MY_EMAIL = "harrismohsin9@gmail.com"
APP_PASSWORD = "zbwbtxrlfwiwynbu"  # 16-char App Password
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

msg = MIMEText("This is a test email from Flask contact form setup.")
msg['Subject'] = "Test Email"
msg['From'] = MY_EMAIL
msg['To'] = MY_EMAIL

try:
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(MY_EMAIL, APP_PASSWORD)
        server.sendmail(MY_EMAIL, MY_EMAIL, msg.as_string())
    print("✅ SMTP test email sent successfully!")
except Exception as e:
    print("❌ SMTP test failed:", e)
