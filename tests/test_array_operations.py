import numpy as np
import pytest

from practic_4.array_operations import (
    count_positives_above_main_diag,
    print_diagonals,
    print_statistics,
    row_with_max_average,
    sum_positives_in_nonzero_rows,
    sum_rows_and_cols,
)


@pytest.fixture
def sample_array():
    return np.array([[1.0, -2.0, 3.0], [4.0, 5.0, -6.0], [7.0, 8.0, 9.0]])


def test_sum_rows_and_cols(sample_array, capsys):
    sum_rows_and_cols(sample_array)
    captured = capsys.readouterr().out
    assert "Сумма строк:" in captured
    assert "Сумма столбцов:" in captured


def test_print_diagonals(sample_array, capsys):
    print_diagonals(sample_array)
    captured = capsys.readouterr().out
    assert "Главная диагональ:" in captured
    assert "Побочная диагональ:" in captured


def test_count_positives_above_main_diag(sample_array, capsys):
    count_positives_above_main_diag(sample_array)
    captured = capsys.readouterr().out
    # Выше главной диагонали: -2, 3, -6 -> положительных 1
    assert "1" in captured


def test_row_with_max_average(sample_array, capsys):
    row_with_max_average(sample_array)
    captured = capsys.readouterr().out
    # Средние по строкам: 0.67, 1.0, 8.0 -> строка 3 (с 1)
    assert "3" in captured


def test_sum_positives_in_nonzero_rows(sample_array, capsys):
    sum_positives_in_nonzero_rows(sample_array)
    captured = capsys.readouterr().out
    assert "Сумма положительных" in captured


def test_print_statistics(sample_array, capsys):
    print_statistics(sample_array)
    captured = capsys.readouterr().out
    assert "Минимальный элемент: -6.0" in captured
    assert "Максимальный элемент: 9.0" in captured
    assert "Среднее значение:" in captured