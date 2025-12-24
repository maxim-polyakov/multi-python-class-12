from abc import ABC, abstractmethod


class Product(ABC):
    @abstractmethod
    def describe(self):
        pass

    @abstractmethod
    def get_price(self):
        pass