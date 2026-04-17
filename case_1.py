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


def check_balance(brackets_string):
    """
    Проверяет сбалансированность скобок в строке.

    Args:
        brackets_string: строка, содержащая скобки

    Returns:
        bool: True если скобки сбалансированы, False в противном случае
    """
    # Словарь соответствия открывающих и закрывающих скобок
    brackets_map = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    # Множество открывающих скобок для быстрой проверки
    opening_brackets = set(brackets_map.values())

    # Создаем стек
    stack = Stack()

    # Перебираем каждый символ в строке
    for char in brackets_string:
        # Если символ - открывающая скобка, помещаем её в стек
        if char in opening_brackets:
            stack.push(char)

        # Если символ - закрывающая скобка
        elif char in brackets_map:
            # Если стек пуст - нет соответствующей открывающей скобки
            if stack.is_empty():
                return False

            # Извлекаем верхний элемент стека
            top_bracket = stack.pop()

            # Проверяем, соответствует ли открывающая скобка закрывающей
            if top_bracket != brackets_map[char]:
                return False

        # Игнорируем любые другие символы (если нужно проверять только скобки)
        # Если нужно проверять только скобки, можно закомментировать else
        # else:
        #     return False  # если обнаружен посторонний символ

    # После обработки всех символов стек должен быть пустым
    return stack.is_empty()


def main():
    """Основная функция для ввода данных и вывода результата"""

    # Вариант 1: Ввод строки с клавиатуры
    print("Введите строку со скобками для проверки:")
    user_input = input().strip()

    # Вариант 2: Для тестирования можно использовать предопределенные примеры
    # Раскомментируйте нужную строку для тестирования

    # Тестовые примеры (раскомментируйте для автоматического тестирования)
    test_cases = [
        ("(((([{}]))))", True),  # Сбалансированно
        ("[([])((([[[]]])))]{()}", True),  # Сбалансированно
        ("{{[()]}}", True),  # Сбалансированно
        ("}{}", False),  # Несбалансированно
        ("{{[(])]}}", False),  # Несбалансированно
        ("[[{())}]", False),  # Несбалансированно
    ]

    # Проверка введенной строки
    if check_balance(user_input):
        print("Сбалансированно")
    else:
        print("Несбалансированно")

    # Дополнительно: тестирование всех примеров
    print("\n--- Тестирование предопределенных примеров ---")
    for test_string, expected in test_cases:
        result = check_balance(test_string)
        status = "✓" if result == expected else "✗"
        print(f"{status} {test_string:30} -> {'Сбалансированно' if result else 'Несбалансированно'}")


if __name__ == "__main__":
    main()