from EmailNotification import EmailNotification
from SMSNotification import SMSNotification
print("=== Email уведомления ===")
email1 = EmailNotification("user@example.com", "Привет, это тестовое сообщение")
print(email1.get_details())
email1.send()
print(email1.get_details())
print()

email2 = EmailNotification("admin@example.com", "Важное сообщение")
email2.send()
print(email2.get_details())
email2.retry()
print(email2.get_details())
print()

print("=== SMS уведомления ===")
sms1 = SMSNotification("+79991234567", "Привет, это тестовое сообщение")
print(sms1.get_details())
sms1.send()
print(sms1.get_details())
print()

sms2 = SMSNotification("+79997654321", "Важное сообщение")
sms2.send()
print(sms2.get_details())
sms2.retry()
print(sms2.get_details())