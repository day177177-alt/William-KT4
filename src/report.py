"""Текстовый отчёт и два графика SVG без внешних зависимостей."""
from html import escape


def chart(path, title, values):
    width = max(values.values()) or 1
    height = 100 + 72 * len(values)
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<g font-family="Arial, sans-serif" fill="#152522" font-size="22">',
        f'<text x="28" y="46" font-weight="bold">{escape(title)}</text>'
    ]
    for index, (name, value) in enumerate(values.items()):
        y = 84 + 72 * index
        size = 460 * value / width
        lines.extend([
            f'<text x="28" y="{y+25}">{escape(name)}</text>',
            f'<rect x="200" y="{y}" width="{size}" height="34"'
            ' fill="#14715f"/>',
            f'<text x="{214+size}" y="{y+25}">{value:.2f}</text>'
        ])
    path.write_text("\n".join(lines + ["</g></svg>"]), encoding="utf-8")


def save(folder, total, groups, skipped):
    folder.mkdir(parents=True, exist_ok=True)
    counts = {name: row["count"] for name, row in groups.items()}
    means = {name: row["mean"] for name, row in groups.items()}
    chart(folder / "count.svg", "Количество команд, шт.", counts)
    chart(folder / "time.svg", "Среднее время ответа, мс", means)
    slow = max(means, key=means.get)
    lines = [
        "William. Анализ журнала команд",
        f"Принято записей: {total['count']}. Пропущено: {skipped}.",
        f"Среднее время: {total['mean']:.2f} мс.",
        f"Минимум: {total['minimum']} мс. Максимум: {total['maximum']} мс.",
        ""
    ]
    for name in groups:
        avg = means[name]
        lines.append(f"{name}: {counts[name]} шт., в среднем {avg:.2f} мс.")
    lines.append(f"\nНаибольшее среднее время у группы «{slow}» "
                 f"({means[slow]:.2f} мс).")
    text = "\n".join(lines)
    (folder / "report.txt").write_text(text + "\n", encoding="utf-8")
    return text
