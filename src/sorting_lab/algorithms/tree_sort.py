"""Tree Sort using a binary search tree."""

from __future__ import annotations
from dataclasses import dataclass
from collections.abc import Sequence
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass(slots=True)
class _Node(Generic[T]):
    value: T
    left: "_Node[T] | None" = None
    right: "_Node[T] | None" = None

    def insert(self, value: T) -> None:
        """Insert ``value`` into the subtree rooted at this node."""
        if value < self.value:
            if self.left is None:
                self.left = _Node(value)
            else:
                self.left.insert(value)
        else:
            if self.right is None:
                self.right = _Node(value)
            else:
                self.right.insert(value)

    def inorder(self, out: list[T]) -> None:
        """Append an inorder traversal to ``out``."""
        if self.left is not None:
            self.left.inorder(out)
        out.append(self.value)
        if self.right is not None:
            self.right.inorder(out)


def tree_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using unbalanced Binary Search Tree Sort."""
    arr = list(data)
    if not arr:
        return []
    root = _Node(arr[0])
    for value in arr[1:]:
        root.insert(value)
    result: list[T] = []
    root.inorder(result)
    return result
