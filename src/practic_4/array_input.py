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
                    while True:
                        try:
                            value = float(input(f"Элемент [{i}][{j}]: "))
                            row.append(value)
                            break
                        except ValueError:
                            print("Ошибка: введите число.")
                array_data.append(row)
            return np.array(array_data)

        elif choice == "2":
            return np.random.randint(0, 101, size=(rows, cols))

        elif choice == "3":
            return None


def create_array() -> np.ndarray:
    """Создаёт массив numpy, запрашивая размер и заполнение у пользователя."""
    while True:
        size = get_array_size()
        array = fill_array(size)
        if array is not None:
            return array
