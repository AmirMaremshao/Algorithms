import ctypes

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None
        self.prev = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def head_append(self, el):
        new_node = Node(el)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next = self.head

        self.head = new_node
        self.size += 1

    def tail_append(self, el):
        new_node = Node(el)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next = new_node

        self.tail = new_node
        self.size += 1

    def middle_append(self, after, el):
        new_node = Node(el)
        current = self.head
        while current is not None:
            if current.data == after:
                break
            current = current.next

        if current is None:
            raise KeyError(f'{after} is not found in the list')

        if current == self.tail:
            self.tail = new_node

        new_node.next = current.next
        current.next = new_node
        self.size += 1

    def search(self, el):
        search = self.head
        while search is not None:
            if search.data == el:
                return search
            search = search.next

        return None

    def __str__(self):
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.data))
            current = current.next
        return " -> ".join(values) if values else "Empty"




class TwoLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def head_append(self, el):
        new_node = Node(el)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size += 1

    def tail_append(self, el):
        new_node = Node(el)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

        self.size += 1

    def middle_append(self, after, el):
        new_node = Node(el)
        current = self.head
        while current is not None:
            if current.data == after:
                break
            current = current.next

        if current is None:
            raise KeyError(f'{after} is not found in the list')

        new_node.prev = current
        new_node.next = current.next

        if current.next is not None:
           current.next.prev = new_node
        else:
            self.tail = new_node

        current.next = new_node
        self.size += 1

    def search(self, el):
        search = self.head
        while search is not None:
            if search.data == el:
                return search
            search = search.next

        return None

    def __str__(self):
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.data))
            current = current.next
        return " <-> ".join(values) if values else "Empty"


class Stack1:
    def __init__(self):
        self.head = None
        self.size = 0

    def push(self, el):
        new_node = Node(el)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def pop(self):
        if self.head is None:
            raise KeyError("No elements in the stack")

        el = self.head
        self.head = self.head.next
        self.size -= 1
        return el.data

    def __str__(self):
        values = []
        current = self.head
        while current is not None:
            values.append(str(current.data))
            current = current.next
        return " - ".join(values) if values else "Empty"


class DilativeArray:
    def __init__(self):
        self.count = 1
        self.size = 0
        self.capacity = 1
        self.array = self.make_array(self.capacity)
        self.top = None

    def append(self, el):
        if self.size == self.capacity:
            self.resize()
            print(f'slow')
        else:
            print(f'fast')

        self.array[self.size] = el
        self.top = el
        self.size += 1

    def resize(self):
        new_cap = self.capacity * 2
        new_array = self.make_array(new_cap)

        for i in range(self.size):
            self.count += 1
            new_array[i] = self.array[i]

        self.array = new_array
        self.capacity = new_cap

    def make_array(self, capacity):
        return (capacity * ctypes.py_object)()

    def pop(self):
        if self.top is None:
            raise KeyError(f'Stack has no elements')
        else:
            pop_el = self.top
            self.array[self.size - 1] = None
            self.size -= 1
            self.top = self.array[self.size - 1] if self.size > 0 else None
            return pop_el

    def __str__(self):
        values = []
        for i in range(self.size):
            values.append(self.array[i])
        return " - ".join(map(str, values)) if values else "Empty"


class Stack2:
    def __init__(self, size):
        self.size = size
        self.array = self.make_array(size)
        self.top = 0

    def is_empty(self):
        return self.top == 0

    def is_full(self):
        return self.top == self.size

    def push(self, el):
        if self.is_full():
            raise OverflowError("Stack is full")
        else:
            self.array[self.top] = el
            self.top += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        else:
            self.top -= 1
            pop_el = self.array[self.top]
            self.array[self.top] = None
            return pop_el

    def show_top(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        else:
            return self.array[self.top - 1]

    def make_array(self, size):
        return (size * ctypes.py_object)()

    def __str__(self):
        values = []
        for i in range(self.size):
            values.append(self.array[i])
        return " - ".join(map(str, values)) if values else "Empty"


class Que:
    def __init__(self, size):
        self.size = size
        self.array = self.make_array(size)
        self.top = 0
        self.tail = 0
        self.count = 0

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.size

    def enque(self, el):
        if self.is_full():
            raise OverflowError("Que is full")
        else:
            self.array[self.tail] = el
            self.tail = (self.tail + 1) % self.size
            self.count += 1

    def deque(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        else:
            deque_el = self.array[self.top]
            self.array[self.top] = None
            self.top = (self.top + 1) % self.size
            self.count -= 1
            return deque_el

    def show_top(self):
        if self.is_empty():
            raise IndexError("Que is empty")
        else:
            return self.array[self.top]

    def make_array(self, size):
        return (size * ctypes.py_object)()

    def resize(self):
        new_size = self.size*2
        new_array = self.make_array(new_size)
        idx = self.top
        for i in range(self.count):
            new_array[i] = self.array[idx]
            idx = (idx + 1) % self.size

        self.array = new_array
        self.size = new_size
        self.top = 0
        self.tail = self.count

    def __str__(self):
        values = []
        idx = self.top
        for _ in range(self.count):
            values.append(self.array[idx])
            idx = (idx + 1) % self.size
        return " - ".join(map(str, values))


class Deque:
    def __init__(self, size):
        self.size = size
        self.array = self.make_array(size)
        self.top = 0
        self.tail = 0
        self.count = 0

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.size

    def push_front(self, el):
        if self.is_full():
            raise OverflowError("Que is full")
        else:
            self.top = (self.top - 1 + self.size) % self.size
            self.array[self.top] = el
            self.count += 1

    def push_back(self, el):
        if self.is_full():
            raise OverflowError("Que is full")
        else:
            self.array[self.tail] = el
            self.tail = (self.tail + 1) % self.size
            self.count += 1

    def pop_front(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        else:
            front_el = self.array[self.top]
            self.array[self.top] = None
            self.top = (self.top + 1) % self.size
            self.count -= 1
            return front_el

    def pop_back(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        else:
            self.tail = (self.tail - 1 + self.size) % self.size
            back_el = self.array[self.tail]
            self.array[self.tail] = None
            self.count -= 1
            return back_el

    def make_array(self, size):
        return (size * ctypes.py_object)()

    def resize(self):
        new_size = self.size*2
        new_array = self.make_array(new_size)
        idx = self.top
        for i in range(self.count):
            new_array[i] = self.array[idx]
            idx = (idx + 1) % self.size

        self.array = new_array
        self.size = new_size
        self.top = 0
        self.tail = self.count

    def __str__(self):
        values = []
        idx = self.top
        for _ in range(self.count):
            values.append(self.array[idx])
            idx = (idx + 1) % self.size
        return " - ".join(map(str, values))




### VK course addition

class StackIsEmpty(Exception):
    """Исключение выбрасывается при попытке извлечь элемент из пустого стека."""
    pass


class Stack:
    """Простая реализация стека."""

    def __init__(self, items=None) -> None:
        if items is None:
            self._items = []
        else:
            self._items = list(items)

    def push(self, value) -> None:
        """Добавляет элемент на вершину стека."""
        self._items.append(value)

    def pop(self):
        """
        Удаляет и возвращает верхний элемент стека.

        Raises:
            StackIsEmpty: если стек пуст.
        """
        if not self._items:
            raise StackIsEmpty("Стек пуст.")

        return self._items.pop()

    def clear(self) -> None:
        """Полностью очищает стек."""
        self._items.clear()

    def __len__(self) -> int:
        """Возвращает количество элементов в стеке."""
        return len(self._items)

    def __str__(self) -> str:
        """Возвращает строку вида Stack(1, 2, 3)."""
        items_as_string = ", ".join(str(item) for item in self._items)
        return f"Stack({items_as_string})"

    def __repr__(self) -> str:
        """Возвращает строку для воссоздания объекта."""
        return f"Stack({self._items!r})"

    def __iter__(self):
        """Возвращает итератор по элементам стека."""
        return iter(self._items)

    def __contains__(self, value) -> bool:
        """Проверяет наличие элемента в стеке."""
        return value in self._items

    def __getitem__(self, index):
        """
        Возвращает элемент по индексу.

        Поддерживает отрицательную индексацию и выбрасывает IndexError
        стандартным образом.
        """
        return self._items[index]

    def __enter__(self):
        """Возвращает текущий объект стека при входе в контекст."""
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        """
        Гарантированно очищает стек при выходе из контекста.

        Исключения не подавляются.
        """
        self.clear()
        return False

    def __eq__(self, other) -> bool:
        """Сравнивает два стека по содержимому."""
        if not isinstance(other, Stack):
            return NotImplemented

        return self._items == other._items
