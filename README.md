# William. Анализ журнала команд

Итоговый проект КТ5 по дисциплине «Процессы разработки ПО». Модуль dialog из КТ4 определяет тип команды. Приложение сравнивает время ответа по типам и сохраняет два графика и отчёт. Работает локально без микрофона и подключения к сети.

## Запуск в Windows
Скачайте Code → Download ZIP, распакуйте архив. Откройте терминал в папке с main.py. Нужен Python 3.12. Дополнительные пакеты для запуска не требуются.

    py main.py
    start output\time.svg

В PowerShell вместо start можно использовать Invoke-Item. Для Linux и macOS используйте python3 main.py. Файл output/report.txt содержит расчёты и вывод, count.svg показывает частоту, time.svg показывает среднюю задержку. Оба SVG открываются в браузере.

## Свой набор

    py main.py data/commands.csv --out demo

CSV в UTF-8 с заголовком id,command,ms. ID целый положительный, время в целых миллисекундах от нуля. Повторный ID пропускается после первой корректной строки. Учебные времена заданы вручную. В демонстрации из 15 строк остаётся 12, среднее 152,50 мс, минимум 40, максимум 330. Это иллюстрация метода, а не замер производительности устройства.

## Проверки

    py -m pip install -r requirements.txt
    py -m flake8 src tests main.py
    py -m pytest -q

[Проверки GitHub Actions](https://github.com/day177177-alt/William-KT4/actions) запускаются при push и pull_request. В CI flake8 проверяет src и tests, а pytest запускает также main через сквозной тест.

## Материалы защиты
[Бэклог](docs/backlog.md) · [Доска](docs/board.md) · [Истории](docs/requirements.md) · [Архитектура](docs/architecture.md) · [Ретроспектива](docs/retro.md)

История разработки: [диалог](https://github.com/day177177-alt/William-KT4/pull/1), [журнал и метрики](https://github.com/day177177-alt/William-KT4/pull/2), [отчёт и проверка](https://github.com/day177177-alt/William-KT4/pull/3). Для ссылок на PR и CI откройте репозиторий на GitHub.
