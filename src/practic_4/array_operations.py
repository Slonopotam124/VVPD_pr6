import numpy as np


def print_array(arr: np.ndarray) -> None:
    """Выводит массив и его размерность в формате (строки x столбцы)."""
    print(f"Массив:\n {arr}\nРазмер: {'x'.join(map(str, arr.shape))}")


def sum_rows_and_cols(arr: np.ndarray) -> None:
    """Вычисляет и выводит суммы элементов для каждой строки
    и каждого столбца массива."""
    row_sums = np.sum(arr, axis=1)
    col_sums = np.sum(arr, axis=0)
    print(f"Сумма строк: {row_sums}")
    print(f"Сумма столбцов: {col_sums}")


def _get_diagonals(arr: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Возвращает главную и побочную диагонали массива."""
    main_diag = np.diag(arr)
    secondary_diag = np.diag(np.fliplr(arr))
    return main_diag, secondary_diag


def print_diagonals(arr: np.ndarray) -> None:
    """Выводит элементы главной и побочной диагоналей массива."""
    main_diag, secondary_diag = _get_diagonals(arr)
    print("Главная диагональ:", main_diag)
    print("Побочная диагональ:", secondary_diag)


def count_positives_above_main_diag(arr: np.ndarray) -> None:
    """Подсчитывает и выводит количество положительных элементов,
    расположенных строго выше главной диагонали."""
    upper_elements = arr[np.triu_indices_from(arr, k=1)]
    result = np.sum(upper_elements > 0)
    print(
        f"Количество положительных элементов массива, расположенных выше"
        f" главной диагонали: {result}"
    )


def row_with_max_average(arr: np.ndarray) -> None:
    """Находит и выводит индекс (номер) строки с максимальным средним
    арифметическим значением ее элементов."""
    row_means = np.mean(arr, axis=1)
    row_number = int(np.argmax(row_means)) + 1
    print(
        f"Номер строки, в которой среднеарифмeтическое значение ее "
        f"элементов имеет максимальное значение: {row_number}"
    )


def sum_positives_in_nonzero_rows(arr: np.ndarray) -> None:
    """Находит строки, не содержащие нулей, и выводит сумму всех положительных
    элементов в этих строках."""
    no_zeros_mask = np.all(arr != 0, axis=1)
    valid_rows = arr[no_zeros_mask]
    result = np.sum(valid_rows[valid_rows > 0])
    print(
        f"Сумма положительных элементов двумерного массива,"
        f"которые стоят в строках,"
        f"не содержащих нулевых элементов: {result}"
    )


def print_statistics(arr: np.ndarray) -> None:
    """Выводит минимальное, максимальное и среднее значения
    элементов массива."""
    print(f"Минимальный элемент: {np.min(arr)}")
    print(f"Максимальный элемент: {np.max(arr)}")
    print(f"Среднее значение: {np.mean(arr):.4f}")
