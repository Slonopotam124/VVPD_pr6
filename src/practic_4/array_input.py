from __future__ import annotations
import numpy as np


def get_array_size() -> tuple[int, int]:
    """Получение корректных размеров массива от пользователя"""
    while True:
        try:
            rows = int(input("Введите высоту массива (количество строк): "))
            cols = int(input("Введите ширину массива (количество столбцов): "))
            if rows <= 0 or cols <= 0:
                print("Размеры матрицы должны быть положительными числами.")
                continue
            return (rows, cols)
        except ValueError:
            print("Ошибка: пожалуйста, введите целые числа.")


def _read_float(prompt: str) -> float:
    """Читает число с плавающей точкой, пока пользователь не введёт корректное
    значение."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Ошибка: введите число.")


def fill_array(size: tuple[int, int]) -> np.ndarray | None:
    """Заполнение массива пользователем"""
    while True:
        rows, cols = size
        choice = input(
            "Способ заполнения массива [1] Вручную | "
            "[2] Случайно (от 0 до 100) | [3] Назад: "
        )
        if choice == "1":
            print("\nВвод элементов массива:")
            array_data = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    value = _read_float(f"Элемент [{i}][{j}]: ")
                    row.append(value)
                array_data.append(row)
            return np.array(array_data, dtype=float)

        elif choice == "2":
            return np.random.randint(0, 101, size=(rows, cols)).astype(float)

        elif choice == "3":
            return None

        else:
            print("Ошибка: выберите 1, 2 или 3.")


def create_array() -> np.ndarray | None:
    """Создаёт массив numpy, запрашивая размер и заполнение у пользователя."""
    size = get_array_size()
    return fill_array(size)
