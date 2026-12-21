"""Метрики времени ответа по типам команд."""
from statistics import mean

LABELS = {"open": "Открытие", "stop": "Остановка", "question": "Вопрос"}


def metrics(values):
    if not values:
        raise ValueError("Нет измерений")
    return dict(count=len(values), mean=mean(values),
                minimum=min(values), maximum=max(values))


def analyze(events):
    groups = {}
    for kind, ms in events:
        groups.setdefault(LABELS[kind], []).append(ms)
    total = metrics([ms for _, ms in events])
    return total, {key: metrics(values) for key, values in groups.items()}
