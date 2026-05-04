from __future__ import annotations

from sorting_lab.cli import main


def test_cli_sort_outputs_sorted_list(capsys) -> None:
    assert main(["sort", "--algorithm", "quick_sort", "--data", "5,3,1,4,2"]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "[1, 2, 3, 4, 5]"


def test_cli_sort_accepts_runfusion_sort(capsys) -> None:
    assert main(["sort", "--algorithm", "runfusion_sort", "--data", "5,3,1,4,2"]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "[1, 2, 3, 4, 5]"


def test_cli_generate_outputs_dataset(capsys) -> None:
    assert main(["generate", "--dataset", "already_sorted", "--n", "5"]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "[0, 1, 2, 3, 4]"
