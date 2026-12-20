import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np

from practic_4 import array_operations as ops

from practic_4.array_input import create_array


def operations_menu(arr: np.ndarray) -> None:
    """Подменю для выполнения функций над созданным массивом."""
    while True:
        print("\n" + "=" * 40)
        print("ВЫПОЛНЕНИЕ ФУНКЦИЙ:")
        print("а) Вывести текущий массив на экран [1]")
        print("б) Найти сумму элементов строк и столбцов [2]")
        print("в) Вывести элементы главной и побочной диагоналей [3]")
        print("г) Найти количество положительных элементов выше главной диагонали [4]")
        print("д) Найти строку с максимальным средним арифметическим [5]")
        print("е) Найти сумму положительных элементов в строках без нулей [6]")
        print("ж) Показать статистику (min/max/mean) [7]")
        print("з) Назад [8]")
        print("=" * 40)

        choice = input("Выберите пункт меню (1-8): ").strip().lower()

        if choice == "1":
            ops.print_array(arr)
        elif choice == "2":
            ops.sum_rows_and_cols(arr)
        elif choice == "3":
            ops.print_diagonals(arr)
        elif choice == "4":
            ops.count_positives_above_main_diag(arr)
        elif choice == "5":
            ops.row_with_max_average(arr)
        elif choice == "6":
            ops.sum_positives_in_nonzero_rows(arr)
        elif choice == "7":
            break
        else:
            print("Ошибка: неверный пункт меню. Попробуйте снова.")


def main() -> None:
    """Главное меню программы."""
    arr = None

    while True:
        print("\n" + "=" * 40)
        print("1. Создать/перезаписать массив")
        print("2. Выполнение функций")
        print("3. Выход")
        print("=" * 40)

        choice = input("Выберите пункт меню (1-3): ").strip()

        if choice == "1":
            arr = create_array()
            if arr is not None:
                print("\nМассив успешно создан!")
                ops.print_array(arr)

        elif choice == "2":
            if arr is None:
                print("\nОшибка: Сначала необходимо создать массив (Пункт 1).")
            else:
                operations_menu(arr)

        elif choice == "3":
            sys.exit(0)

        else:
            print("Ошибка: неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()
