from xml.etree import ElementTree

from legacy_main import ROOT, run


def test_demo(tmp_path):
    text = run(ROOT / "data/commands.csv", tmp_path)
    assert "Принято записей: 12. Пропущено: 3." in text
    assert "152.50 мс" in text
    assert "«Вопрос» (300.00 мс)" in text
    assert (tmp_path / "report.txt").read_text(encoding="utf8") == text + "\n"
    for name in ("count.svg", "time.svg"):
        root = ElementTree.parse(tmp_path / name).getroot()
        assert len(root.findall(".//{*}rect")) == 4


def test_zero_time(tmp_path):
    path = tmp_path / "zero.csv"
    path.write_text("id,command,ms\n1,Стоп,0\n", encoding="utf8")
    assert "0.00 мс" in run(path, tmp_path / "out")
