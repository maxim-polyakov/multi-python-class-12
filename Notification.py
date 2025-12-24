from abc import ABC, abstractmethod


class Notification(ABC):
    @abstractmethod
    def send(self):
        pass

    @abstractmethod
    def get_details(self):
        pass

    @abstractmethod
    def retry(self):
        pass