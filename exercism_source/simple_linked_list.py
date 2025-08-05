from __future__ import annotations
from typing import Any, Iterator


class EmptyListException(Exception):
    pass


class Node:
    def __init__(self,
                 value: int,
                 # _next: Node | None = None
                 ) -> None:
        self.value = value
        self.next_node: Node | None = None

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self):
        class_name = self.__class__.__name__

        return f"{class_name}({self.value!r}, {self.next_node!r})"


class LinkedList:
    root: Node | None
    _current_node: Node | None

    def __init__(self,
                 _root: Node | None = None
                 ) -> None:
        self.root = _root
        self._current_node = None

    def __iter__(self) -> Iterator:
        self._current_node = self.root
        return self

    def __next__(self):
        if self._current_node is None:
            raise StopIteration
        value = self._current_node.value
        self._current_node = self._current_node.next_node
        return value

    def push(self, value: int) -> None:
        """Inserts a new node as the head"""
        new_node = Node(value)
        new_node.next_node = self.root
        self.root = new_node

    def pop(self) -> int:
        """Removes the current head and returns its value"""
        value = self.root.value
        self.root = self.root.next_node
        return value
    def reversed(self) -> list[int, ...]:
        """Returns a list of list in the order they were added"""
        values = []
        current = self.root
        while current is not None:
            values.append(current.value)
            current = current.next_node
        return values

def __repr__(self):
        class_name = self.__class__.__name__

        return f"{class_name}({self.root!r})"


