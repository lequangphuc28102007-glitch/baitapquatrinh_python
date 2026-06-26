from abc import ABC, abstractmethod


class BaseInfo(ABC):
    @abstractmethod
    def show_info(self):
        pass


class Book(BaseInfo):

    def __init__(self, book_id, title, author, quantity):
        self.id = book_id
        self.title = title
        self.author = author

        if not isinstance(quantity, int):
            raise TypeError("Quantity must be integer.")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.__quantity = quantity

    @property
    def quantity(self):
        return self.__quantity

    def borrow(self):
        if self.__quantity <= 0:
            raise ValueError("Book out of stock.")

        self.__quantity -= 1

    def return_book(self):
        self.__quantity += 1

    def show_info(self):
        print(
            f"{self.id} | {self.title} | {self.author} | Quantity: {self.__quantity}"
        )

    def __str__(self):
        return (
            f"{self.id} | {self.title} | "
            f"{self.author} | {self.__quantity}"
        )