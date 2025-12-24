from Notification import Notification
import random
class SMSNotification(Notification):
    def __init__(self, phone, message):
        self.phone = phone
        self.message = message
        self.status = "не отправлено"

    def send(self):
        # Симуляция успешной или неуспешной отправки
        success = random.choice([True, False])
        if success:
            self.status = "отправлено"
            print(f"SMS отправлен на номер {self.phone}")
        else:
            self.status = "ошибка отправки"
            print(f"Ошибка отправки SMS на номер {self.phone}")

    def get_details(self):
        return f"SMS: {self.phone} - {self.message} (Статус: {self.status})"

    def retry(self):
        if self.status != "отправлено":
            print("Повторная попытка отправки SMS...")
            self.send()
        else:
            print("SMS уже успешно отправлен")