from abc import ABC, abstractmethod

class BaseEntity(ABC):
    @abstractmethod
    def show_info():
        pass


class Book(BaseEntity):
    def __init__(self, id, title, author, quantity):
        self.id = id
        self.title = title
        self.author = author
        self.__quantity = quantity

    # Getter
    @property
    def quantity(self):
        return self.__quantity
    # Setter
    @quantity.setter
    def quantity(self, value):
        if not isinstance(value, int):
            raise ValueError("Số lượng phải là một số nguyên!")
        if value < 0:
            raise ValueError("Số lượng không được phép âm!")
        self.__quantity = value

    def show_info(self):
        print(f"{self.id} | {self.title} | {self.author} | {self.__quantity}")