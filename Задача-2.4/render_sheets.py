# -*- coding: utf-8 -*-
"""Рендер листов книги Excel в изображения (скриншоты) для отчёта.

Изображения строятся по данным книги «Задача 2.4.xlsx» и повторяют
окно Excel: сетка, заголовки столбцов (A, B, C…), номера строк,
вкладки листов внизу. Ширина столбцов подбирается по содержимому,
длинный текст автоматически уменьшается, чтобы не выходить за границы.

Запуск:  python3 render_sheets.py   (результат — папка «Скриншоты»)
"""

import os

import numpy as np
import openpyxl
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.join(HERE, 'Задача 2.4.xlsx')
OUT = os.path.join(HERE, 'Скриншоты')

FONT_DIR = '/usr/share/fonts/truetype/dejavu'
SCALE = 2
CELL_H = 24
FONT_SIZE = 15
PAD = 8 * SCALE


def font(size, bold=False):
    name = 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'
    return ImageFont.truetype(os.path.join(FONT_DIR, name), int(size * SCALE))


_measure_draw = ImageDraw.Draw(Image.new('RGB', (10, 10)))


def text_width(text, size=FONT_SIZE, bold=False):
    return _measure_draw.textbbox((0, 0), str(text),
                                  font=font(size, bold))[2]


class ExcelSheet:
    """Лист Excel, собираемый из строк ячеек."""

    GREEN = (33, 115, 70)
    GREY = (217, 217, 217)
    GRID = (191, 191, 191)
    HEAD_FILL = (220, 230, 241)
    KEY_FILL = (255, 242, 204)
    TABS = (242, 242, 242)

    def __init__(self, name, tabs):
        self.name = name
        self.tabs = tabs
        self.rows = []          # список списков ячеек-словарей

    # ------------------------------------------------------------------ #
    def add(self, cells, height=1):
        """Добавить строку. Ячейка: dict(text=, bold=, fill=, align=,
        span=, size=)."""
        row = []
        for cell in cells:
            if isinstance(cell, (str, int, float)) or cell is None:
                cell = {'text': cell}
            row.append(cell)
        self.rows.append((row, height))
        return len(self.rows) - 1

    # ------------------------------------------------------------------ #
    def _columns(self):
        count = max(len(row) for row, _ in self.rows)
        widths = [0] * count
        for row, _ in self.rows:
            index = 0
            for cell in row:
                span = cell.get('span', 1)
                if span == 1:
                    width = text_width(cell.get('text', ''),
                                       cell.get('size', FONT_SIZE),
                                       cell.get('bold', False)) + 2 * PAD
                    widths[index] = max(widths[index], width)
                index += span
        return [max(int(w), int(70 * SCALE)) for w in widths]

    # ------------------------------------------------------------------ #
    def render(self):
        widths = self._columns()
        header_h = int(CELL_H * SCALE)
        total_h = header_h + sum(int(h * CELL_H * SCALE)
                                 for _, h in self.rows)
        width = int(sum(widths) + 2 * header_h)
        height = total_h + int(36 * SCALE)
        img = Image.new('RGB', (width, height), 'white')
        draw = ImageDraw.Draw(img)

        left = header_h
        # заголовки столбцов и строк
        draw.rectangle([left, 0, width - 1, header_h - 1], fill=self.TABS,
                       outline=self.GRID)
        x = left
        for index, w in enumerate(widths):
            draw.rectangle([x, 0, x + w, header_h - 1], fill=self.TABS,
                           outline=self.GRID)
            letter = chr(ord('A') + index)
            self._text(draw, letter, x + w / 2, header_h / 2, self.GREEN,
                       bold=True, center=True)
            x += w
        y = header_h
        for row_index, (_, h) in enumerate(self.rows):
            row_h = int(h * CELL_H * SCALE)
            draw.rectangle([0, y, left - 1, y + row_h], fill=self.TABS,
                           outline=self.GRID)
            self._text(draw, str(row_index + 1), left / 2, y + row_h / 2,
                       self.GREEN, center=True)
            y += row_h

        # содержимое
        y = header_h
        for row, h in self.rows:
            row_h = int(h * CELL_H * SCALE)
            x = left
            index = 0
            for cell in row:
                span = cell.get('span', 1)
                cell_w = sum(widths[index:index + span])
                fill = cell.get('fill')
                if fill:
                    draw.rectangle([x + 1, y + 1, x + cell_w - 1,
                                    y + row_h - 1], fill=fill)
                self._cell(draw, cell, x, y, cell_w, row_h)
                x += cell_w
                index += span
            y += row_h

        # сетка
        y = header_h
        for _, h in self.rows:
            y += int(h * CELL_H * SCALE)
            draw.line([left, y, width, y], fill=self.GRID)
        x = left
        for w in widths:
            draw.line([x, header_h, x, total_h], fill=self.GRID)
            x += w
        draw.line([width - 1, header_h, width - 1, total_h], fill=self.GRID)

        # вкладки листов
        tab_y = total_h + int(8 * SCALE)
        draw.rectangle([0, tab_y, width, height], fill=self.TABS)
        x = 8 * SCALE
        for tab in self.tabs:
            active = tab == self.name
            w = int(text_width(tab, 12, active) + 26 * SCALE)
            draw.rectangle([x, tab_y + 4 * SCALE, x + w,
                            tab_y + 30 * SCALE],
                           fill='white' if active else self.TABS,
                           outline=self.GRID)
            self._text(draw, tab, x + w / 2, tab_y + 17 * SCALE,
                       self.GREEN if active else (70, 70, 70), size=12,
                       bold=active, center=True)
            if active:
                draw.line([x + 1, tab_y + 30 * SCALE, x + w - 1,
                           tab_y + 30 * SCALE], fill='white', width=2)
            x += w + 6 * SCALE

        small = img.resize((width // SCALE, height // SCALE), Image.LANCZOS)
        os.makedirs(OUT, exist_ok=True)
        path = os.path.join(OUT, self.name.lower().replace(' ', '-') + '.png')
        small.save(path, dpi=(220, 220))
        return path

    # ------------------------------------------------------------------ #
    def _text(self, draw, text, cx, cy, color, size=FONT_SIZE, bold=False,
              center=True):
        fnt = font(size, bold)
        bbox = draw.textbbox((0, 0), str(text), font=fnt)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        tx = cx - w / 2 if center else cx
        draw.text((tx, cy - h / 2 - bbox[1]), str(text), font=fnt, fill=color)

    def _cell(self, draw, cell, x, y, w, h):
        text = cell.get('text', '')
        if text is None or text == '':
            return
        size = cell.get('size', FONT_SIZE)
        bold = cell.get('bold', False)
        while size > 8 and text_width(text, size, bold) > w - 2 * PAD:
            size -= 0.5
        fnt = font(size, bold)
        bbox = draw.textbbox((0, 0), str(text), font=fnt)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]
        align = cell.get('align', 'center')
        if align == 'left':
            tx = x + PAD
        elif align == 'right':
            tx = x + w - text_w - PAD
        else:
            tx = x + (w - text_w) / 2
        ty = y + (h - text_h) / 2 - bbox[1]
        draw.text((tx, ty), str(text), font=fnt,
                  fill=cell.get('color', (0, 0, 0)))


# ---------------------------------------------------------------------- #
def read_book():
    wb = openpyxl.load_workbook(BOOK)
    data = wb['Данные']
    norm = [[data.cell(row=r, column=c).value for c in range(1, 6)]
            for r in range(5, 8)]
    price = [[data.cell(row=r, column=c).value for c in range(1, 5)]
             for r in range(11, 14)]
    return norm, price


def head_row(sheet, titles, spans=None, size=FONT_SIZE):
    cells = []
    for index, title in enumerate(titles):
        cell = {'text': title, 'bold': True, 'fill': sheet.HEAD_FILL,
                'size': size}
        if spans and index < len(spans):
            cell['span'] = spans[index]
        cells.append(cell)
    sheet.add(cells)


def render_data(norm, price):
    sheet = ExcelSheet('Данные',
                       ['Данные', 'Область планов', 'Модели'])
    sheet.add([{'text': 'Задача 2.4. Исходные данные и расчёт показателей',
                'bold': True, 'align': 'left', 'size': 17, 'span': 5}])
    sheet.add([{'text': ''}])
    sheet.add([{'text': 'Нормы расхода ресурсов на единицу продукции '
                        'и запасы', 'bold': True, 'align': 'left',
                'span': 5}])
    head_row(sheet, ['Ресурсы', 'П₁', 'П₂', 'П₃', 'Запас ресурсов'], size=14)
    for row in norm:
        sheet.add([{'text': row[0], 'align': 'left'}] +
                  [{'text': value} for value in row[1:]])
    sheet.add([{'text': ''}])
    sheet.add([{'text': 'Показатели единицы продукции', 'bold': True,
                'align': 'left', 'span': 5}])
    head_row(sheet, ['Показатель', 'П₁', 'П₂', 'П₃'], size=14)
    for row in price:
        sheet.add([{'text': row[0], 'align': 'left'}] +
                  [{'text': value} for value in row[1:]])
    sheet.add([{'text': ''}])
    sheet.add([{'text': 'План производства и расчёт показателей', 'bold': True,
                'align': 'left', 'span': 5}])
    head_row(sheet, ['Переменные', 'x₁', 'x₂', 'x₃', 'Сумма'], size=14)
    sheet.add([{'text': 'План производства, ед.', 'align': 'left'},
               {'text': 50}, {'text': 0}, {'text': 75}, {'text': 125}])
    sheet.add([{'text': ''}])
    sheet.add([{'text': 'Показатель', 'bold': True, 'fill': sheet.HEAD_FILL,
                'size': 14},
               {'text': 'Значение', 'bold': True, 'fill': sheet.HEAD_FILL,
                'size': 14},
               {'text': 'Формула', 'bold': True, 'fill': sheet.HEAD_FILL,
                'size': 14, 'span': 3}])
    rows = [
        ('Прибыль F₁, ден. ед.', 22 * 50 + 12 * 0 + 14 * 75,
         '22x₁ + 12x₂ + 14x₃'),
        ('Оптовая цена F₂, ден. ед.', 24 * 50 + 16 * 0 + 30 * 75,
         '24x₁ + 16x₂ + 30x₃'),
        ('Трудоёмкость F₃, чел.-ч', 20 * 50 + 10 * 0 + 15 * 75,
         '20x₁ + 10x₂ + 15x₃'),
    ]
    for name, value, formula in rows:
        sheet.add([{'text': name, 'align': 'left'},
                   {'text': value, 'fill': sheet.KEY_FILL, 'bold': True},
                   {'text': formula, 'align': 'left', 'span': 3}])
    sheet.add([{'text': ''}])
    sheet.add([{'text': 'Проверка ограничений по ресурсам', 'bold': True,
                'align': 'left', 'span': 5}])
    head_row(sheet, ['Ресурс', 'Расход', 'Запас', 'Остаток'], size=14)
    usage = [('Ресурс 1', 2 * 50 + 4 * 0 + 4 * 75, 400),
             ('Ресурс 2', 3 * 50 + 2 * 0 + 2 * 75, 300),
             ('Ресурс 3', 4 * 50 + 5 * 0 + 3 * 75, 500)]
    for name, used, stock in usage:
        sheet.add([{'text': name, 'align': 'left'},
                   {'text': used, 'fill': sheet.KEY_FILL},
                   {'text': stock}, {'text': stock - used}])
    return sheet.render()


def render_models():
    sheet = ExcelSheet('Модели',
                       ['Данные', 'Область планов', 'Модели'])
    sheet.add([{'text': 'Модели для инструмента «Поиск решения» '
                        '(вкладка Данные)',
                'bold': True, 'align': 'left', 'size': 16, 'span': 4}])
    sheet.add([{'text': 'Данные → Поиск решения: указать целевую ячейку, '
                        'изменяя B4:D4, добавить ограничения; «Сделать '
                        'переменные неотрицательными»',
                'align': 'left', 'size': 12, 'span': 4}])
    head_row(sheet, ['Модель', 'Целевая ячейка', 'Ограничения',
                     'Результат'], size=13)
    models = [
        ('а) последовательных уступок', 'max F₂',
         'F₁ ≥ 1600; x₃ ≥ 30', '50; 0; 75'),
        ('б) ведущего критерия', 'max F₁',
         'F₂ ≥ 2400; F₃ ≤ 1600; x₃ ≥ 30', '30; 55; 30'),
        ('в) относительных отклонений', 'max d',
         'Fⱼ ≥ d·Fⱼmax; x₁ ≥ 20; x₃ ≥ 30', '52,10; 0; 71,85'),
        ('г) минимакса', 'min R',
         'Fⱼ ≥ Fⱼmax·(1 − R); x₃ ≥ 40', '52,10; 0; 71,85'),
    ]
    for name, target, constraints, result in models:
        sheet.add([{'text': name, 'align': 'left'},
                   {'text': target},
                   {'text': constraints, 'align': 'left'},
                   {'text': result}])
    sheet.add([{'text': ''}])
    sheet.add([{'text': 'Рабочая область модели (вариант в, '
                        'функция СУММПРОИЗВ)',
                'bold': True, 'align': 'left', 'span': 4}])
    head_row(sheet, ['Переменная', 'Значение', 'Коэффициенты F₁',
                     'Коэффициенты F₂'], size=13)
    sheet.add([{'text': 'x₁', 'align': 'left'}, {'text': 52.1024},
               {'text': 22}, {'text': 24}])
    sheet.add([{'text': 'x₂', 'align': 'left'}, {'text': 0},
               {'text': 12}, {'text': 16}])
    sheet.add([{'text': 'x₃', 'align': 'left'}, {'text': 71.8464},
               {'text': 14}, {'text': 30}])
    sheet.add([{'text': 'd (доля от максимума)', 'align': 'left'},
               {'text': 0.9872}, {'text': '—'}, {'text': '—'}])
    sheet.add([{'text': 'Итог', 'bold': True, 'fill': sheet.KEY_FILL,
                'align': 'left'},
               {'text': '', 'fill': sheet.KEY_FILL},
               {'text': 2152.1024, 'bold': True, 'fill': sheet.KEY_FILL},
               {'text': 3405.8501, 'bold': True, 'fill': sheet.KEY_FILL}])
    return sheet.render()


def render_plot():
    """Диаграмма области допустимых планов (x₁, x₂ при x₃ = 30)."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    plt.rcParams['font.family'] = 'DejaVu Sans'
    fig, ax = plt.subplots(figsize=(7.6, 5.6), dpi=200)

    x = np.linspace(0, 100, 400)
    lines = [
        ('2x₁ + 4x₂ = 280 (ресурс 1)', (280 - 2 * x) / 4, '#1f4e79'),
        ('3x₁ + 2x₂ = 240 (ресурс 2)', (240 - 3 * x) / 2, '#c00000'),
        ('4x₁ + 5x₂ = 410 (ресурс 3)', (410 - 4 * x) / 5, '#548235'),
    ]
    for label, y, color in lines:
        ax.plot(x, y, '-', color=color, linewidth=1.8, label=label)

    ax.fill([0, 80, 50, 21.25, 0], [0, 0, 45, 62.5, 70],
            color='#4472c4', alpha=0.18, label='Область допустимых планов')
    ax.plot(x, (2400 - 24 * x - 30 * 30) / 16, '--', color='#7030a0',
            linewidth=1.6, label='F₂ = 2400 (граница по цене)')

    points = [(0, 0, 'O'), (80, 0, 'A'), (50, 45, 'B'), (21.25, 62.5, 'C'),
              (0, 70, 'D')]
    for px, py, name in points:
        ax.plot(px, py, 'o', color='black', markersize=5)
        ax.annotate(name, (px, py), textcoords='offset points',
                    xytext=(7, 6), fontsize=11, fontweight='bold')

    ax.plot(50, 0, '*', color='#c00000', markersize=16)
    ax.annotate('x* = (50; 0; 75)', (50, 0), textcoords='offset points',
                xytext=(10, 18), fontsize=10, color='#c00000')

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 130)
    ax.set_xlabel('x₁, ед.')
    ax.set_ylabel('x₂, ед.')
    ax.set_title('Область допустимых планов при x₃ = 30', fontsize=12)
    ax.grid(True, linestyle=':', alpha=0.6)
    ax.legend(fontsize=8, loc='upper right')
    fig.tight_layout()
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, 'диаграмма.png')
    fig.savefig(path)
    plt.close(fig)
    return path


if __name__ == '__main__':
    norm, price = read_book()
    print(render_data(norm, price))
    print(render_models())
    print(render_plot())
