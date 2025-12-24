import random
from Notification import Notification
class EmailNotification(Notification):
    def __init__(self, recipient, message):
        self.recipient = recipient
        self.message = message
        self.status = "не отправлено"

    def send(self):
        # Симуляция успешной или неуспешной отправки
        success = random.choice([True, False])
        if success:
            self.status = "отправлено"
            print(f"Email отправлен получателю {self.recipient}")
        else:
            self.status = "ошибка отправки"
            print(f"Ошибка отправки email получателю {self.recipient}")

    def get_details(self):
        return f"Email: {self.recipient} - {self.message} (Статус: {self.status})"

    def retry(self):
        if self.status != "отправлено":
            print("Повторная попытка отправки email...")
            self.send()
        else:
            print("Email уже успешно отправлен")