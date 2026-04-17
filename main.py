class Stack:
    def __init__(self):
        """Инициализация пустого стека"""
        self._items = []

    def is_empty(self):
        """Проверка стека на пустоту"""
        return len(self._items) == 0

    def push(self, item):
        """Добавляет новый элемент на вершину стека"""
        self._items.append(item)

    def pop(self):
        """Удаляет и возвращает верхний элемент стека"""
        if self.is_empty():
            raise IndexError("pop из пустого стека")
        return self._items.pop()

    def peek(self):
        """Возвращает верхний элемент стека без удаления"""
        if self.is_empty():
            raise IndexError("peek из пустого стека")
        return self._items[-1]

    def size(self):
        """Возвращает количество элементов в стеке"""
        return len(self._items)