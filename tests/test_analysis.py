import pytest

from src.analyze import analyze, metrics
from src.load import load


def test_cleanup(tmp_path):
    path = tmp_path / "log.csv"
    path.write_text("id,command,ms\n1, СТОП ,0\n1,Стоп,3\n2,,1\n"
                    "3,Стоп,-1\n4,Стоп,abc\n5,Стоп,2\n", encoding="utf8")
    assert load(path) == ([("stop", 0), ("stop", 2)], 4)


@pytest.mark.parametrize("data", ["id,ms\n", "id,command,ms\n1,,4\n"])
def test_bad_csv(tmp_path, data):
    path = tmp_path / "log.csv"
    path.write_text(data, encoding="utf8")
    with pytest.raises(ValueError):
        load(path)


def test_empty():
    with pytest.raises(ValueError):
        metrics([])


def test_weighted_average():
    total, groups = analyze([("stop", 0), ("stop", 30), ("open", 60)])
    assert total == dict(count=3, mean=30, minimum=0, maximum=60)
    assert groups["Остановка"]["mean"] == 15
