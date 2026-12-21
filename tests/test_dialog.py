from src.dialog import handle_text


def test_stop():
    assert handle_text(" СТОП ") == {"intent": "stop"}


def test_open():
    assert handle_text("Открой браузер") == {
        "intent": "open", "target": "браузер"
    }


def test_question():
    assert handle_text("Как дела?")["intent"] == "question"


def test_empty():
    assert handle_text("  ")["intent"] == "error"


def test_invalid():
    assert handle_text(None)["intent"] == "error"
