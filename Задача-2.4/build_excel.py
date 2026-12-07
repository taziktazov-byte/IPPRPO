# -*- coding: utf-8 -*-
"""Построение книги Excel для задачи 2.4 (многокритериальная оптимизация).

Создаёт файл «Задача-2.4/Задача 2.4.xlsx» с листами:
    «Данные»        – исходные данные и формулы критериев и расхода ресурсов;
    «Область планов» – диаграмма области допустимых планов (x1, x2 при x3 = 30)
                       с линией F2 = 2400;
    «Модели»        – формулы моделей всех четырёх методов под «Поиск решения».

Запуск:  pip install openpyxl  &&  python3 build_excel.py
"""

import os

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference, ScatterChart, Series
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'Задача 2.4.xlsx')

THIN = Side(style='thin', color='000000')
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HEAD_FILL = PatternFill('solid', fgColor='DCE6F1')
KEY_FILL = PatternFill('solid', fgColor='FFF2CC')
BOLD = Font(name='Times New Roman', size=12, bold=True)
NORMAL = Font(name='Times New Roman', size=12)
CENTER = Alignment(horizontal='center', vertical='center', wrap_text=True)
LEFT = Alignment(horizontal='left', vertical='center', wrap_text=True)


def style(ws, cell_range, font=NORMAL, align=CENTER, border=BOX, fill=None):
    for row in ws[cell_range]:
        for cell in row:
            cell.font = font
            cell.alignment = align
            if border:
                cell.border = border
            if fill:
                cell.fill = fill


def build_data_sheet(wb):
    ws = wb.active
    ws.title = 'Данные'
    ws['A1'] = 'Задача 2.4. Исходные данные и расчёт показателей'
    ws['A1'].font = Font(name='Times New Roman', size=14, bold=True)
    ws.merge_cells('A1:F1')

    ws['A3'] = 'Нормы расхода ресурсов на единицу продукции и запасы'
    ws['A3'].font = BOLD
    ws.merge_cells('A3:F3')
    headers = ['Ресурсы', 'П₁', 'П₂', 'П₃', 'Наличие ресурсов']
    for index, text in enumerate(headers, start=1):
        ws.cell(row=4, column=index, value=text)
    rows = [
        ['Ресурс 1', 2, 4, 4, 400],
        ['Ресурс 2', 3, 2, 2, 300],
        ['Ресурс 3', 4, 5, 3, 500],
    ]
    for r, row in enumerate(rows, start=5):
        for c, value in enumerate(row, start=1):
            ws.cell(row=r, column=c, value=value)
    style(ws, 'A4:E7')
    for r in (4,):
        style(ws, f'A{r}:E{r}', font=BOLD, fill=HEAD_FILL)

    ws['A9'] = 'Показатели единицы продукции'
    ws['A9'].font = BOLD
    ws.merge_cells('A9:F9')
    for index, text in enumerate(['Показатель', 'П₁', 'П₂', 'П₃'],
                                 start=1):
        ws.cell(row=10, column=index, value=text)
    rows = [
        ['Прибыль, ден. ед.', 22, 12, 14],
        ['Оптовая цена, ден. ед.', 24, 16, 30],
        ['Трудоёмкость, чел.-ч', 20, 10, 15],
    ]
    for r, row in enumerate(rows, start=11):
        for c, value in enumerate(row, start=1):
            ws.cell(row=r, column=c, value=value)
    style(ws, 'A10:D13')
    style(ws, 'A10:D10', font=BOLD, fill=HEAD_FILL)

    # --- расчётный блок плана ---
    ws['A15'] = 'План производства и расчёт показателей'
    ws['A15'].font = BOLD
    ws.merge_cells('A15:F15')
    for index, text in enumerate(['Переменные', 'x₁', 'x₂', 'x₃',
                                  'Всего'], start=1):
        ws.cell(row=16, column=index, value=text)
    ws['B17'] = 50
    ws['C17'] = 0
    ws['D17'] = 75
    ws['A17'] = 'Объёмы производства, ед.'
    style(ws, 'A16:E16', font=BOLD, fill=HEAD_FILL)
    style(ws, 'A17:D17')
    ws['E17'] = '=B17+C17+D17'

    ws['A19'] = 'Показатель'
    ws['B19'] = 'Значение'
    ws['C19'] = 'Формула'
    style(ws, 'A19:C19', font=BOLD, fill=HEAD_FILL)
    ws['A20'] = 'Прибыль F₁, ден. ед.'
    ws['B20'] = '=$B$11*$B$17+$C$11*$C$17+$D$11*$D$17'
    ws['C20'] = '22x₁ + 12x₂ + 14x₃'
    ws['A21'] = 'Оптовая цена F₂, ден. ед.'
    ws['B21'] = '=$B$12*$B$17+$C$12*$C$17+$D$12*$D$17'
    ws['C21'] = '24x₁ + 16x₂ + 30x₃'
    ws['A22'] = 'Трудоёмкость F₃, чел.-ч'
    ws['B22'] = '=$B$13*$B$17+$C$13*$C$17+$D$13*$D$17'
    ws['C22'] = '20x₁ + 10x₂ + 15x₃'
    style(ws, 'A20:C22')
    style(ws, 'B20:B22', fill=KEY_FILL)

    ws['A24'] = 'Проверка ограничений по ресурсам'
    ws['A24'].font = BOLD
    ws.merge_cells('A24:F24')
    for index, text in enumerate(['Ресурс', 'Фактический расход',
                                  'Запас', 'Остаток'], start=1):
        ws.cell(row=25, column=index, value=text)
    ws['A26'] = 'Ресурс 1'
    ws['B26'] = '=$B$5*$B$17+$C$5*$C$17+$D$5*$D$17'
    ws['C26'] = '=$E$5'
    ws['D26'] = '=C26-B26'
    ws['A27'] = 'Ресурс 2'
    ws['B27'] = '=$B$6*$B$17+$C$6*$C$17+$D$6*$D$17'
    ws['C27'] = '=$E$6'
    ws['D27'] = '=C27-B27'
    ws['A28'] = 'Ресурс 3'
    ws['B28'] = '=$B$7*$B$17+$C$7*$C$17+$D$7*$D$17'
    ws['C28'] = '=$E$7'
    ws['D28'] = '=C28-B28'
    style(ws, 'A25:D25', font=BOLD, fill=HEAD_FILL)
    style(ws, 'A26:D28')
    style(ws, 'B26:B28', fill=KEY_FILL)

    for column, width in zip('ABCDEF', (26, 12, 12, 12, 20, 12)):
        ws.column_dimensions[column].width = width
    ws.freeze_panes = 'A4'
    return ws


def build_plot_sheet(wb):
    ws = wb.create_sheet('Область планов')
    ws['A1'] = ('Область допустимых планов при x₃ = 30 '
                '(в координатах x₁, x₂)')
    ws['A1'].font = Font(name='Times New Roman', size=14, bold=True)
    ws.merge_cells('A1:F1')

    ws['A3'] = 'Ограничения'
    ws['A3'].font = BOLD
    for index, text in enumerate(['Ограничение', 'x₁', 'x₂', 'Точки для линии'],
                                 start=1):
        ws.cell(row=4, column=index, value=text)
    # каждая строка: x1 = (b - a3*30)/a1, x2 = (b - a3*30)/a2
    rows = [
        ['1) 2x₁ + 4x₂ ≤ 400 − 4·30 = 280', 2, 4, 280],
        ['2) 3x₁ + 2x₂ ≤ 300 − 2·30 = 240', 3, 2, 240],
        ['3) 4x₁ + 5x₂ ≤ 500 − 3·30 = 410', 4, 5, 410],
    ]
    for r, row in enumerate(rows, start=5):
        for c, value in enumerate(row, start=1):
            ws.cell(row=r, column=c, value=value)
    style(ws, 'A4:D4', font=BOLD, fill=HEAD_FILL)
    style(ws, 'A5:D7')

    ws['A9'] = ('Точки пересечения ограничений с осями '
                '(x₂ = 0 – пересечение с осью x₁, x₁ = 0 – с осью x₂)')
    ws['A9'].font = BOLD
    ws.merge_cells('A9:F9')
    for index, text in enumerate(['Ограничение', 'с осью x₁ (x₂ = 0)',
                                  'с осью x₂ (x₁ = 0)'], start=1):
        ws.cell(row=10, column=index, value=text)
    for r in range(5, 8):
        ws.cell(row=r + 6, column=1,
                value=ws.cell(row=r, column=1).value.split(')')[0] + ')')
        ws.cell(row=r + 6, column=2,
                value=f'=D{r}/B{r}')
        ws.cell(row=r + 6, column=3,
                value=f'=D{r}/C{r}')
    style(ws, 'A10:C10', font=BOLD, fill=HEAD_FILL)
    style(ws, 'A11:C13')

    # координаты вершин области
    ws['A15'] = 'Вершины области допустимых планов'
    ws['A15'].font = BOLD
    ws.merge_cells('A15:F15')
    for index, text in enumerate(['Вершина', 'x₁', 'x₂', 'F₁', 'F₂', 'F₃'],
                                 start=1):
        ws.cell(row=16, column=index, value=text)
    vertices = [
        ('O – начало координат', 0, 0),
        ('A – пересечение с осью x₁', 80, 0),
        ('B – пересечение 1 и 2', 50, 45),
        ('C – пересечение 1 и 3', 21.25, 62.5),
        ('D – пересечение с осью x₂', 0, 70),
    ]
    for r, (name, x1, x2) in enumerate(vertices, start=17):
        ws.cell(row=r, column=1, value=name)
        ws.cell(row=r, column=2, value=x1)
        ws.cell(row=r, column=3, value=x2)
        ws.cell(row=r, column=4,
                value=f'=$B$11*B{r}+$C$11*C{r}+$D$11*30')
        ws.cell(row=r, column=5,
                value=f'=$B$12*B{r}+$C$12*C{r}+$D$12*30')
        ws.cell(row=r, column=6,
                value=f'=$B$13*B{r}+$C$13*C{r}+$D$13*30')
    style(ws, 'A16:F16', font=BOLD, fill=HEAD_FILL)
    style(ws, 'A17:F21')

    # данные для диаграммы: линии ограничений и линия F2 = 2400
    ws['H4'] = 'x₁'
    ws['I4'] = 'F₂ = 2400'
    for index in range(0, 27):
        x1 = index * 5
        ws.cell(row=5 + index, column=8, value=x1)
        ws.cell(row=5 + index, column=9, value=(2400 - 24 * x1 - 30 * 30) / 16)
    style(ws, 'H4:I4', font=BOLD, fill=HEAD_FILL)

    chart = ScatterChart()
    chart.title = 'Область допустимых планов и ограничение F₂ ≥ 2400'
    chart.style = 13
    chart.x_axis.title = 'x₁, ед.'
    chart.y_axis.title = 'x₂, ед.'
    chart.height = 9
    chart.width = 17
    chart.x_axis.scaling.min = 0
    chart.x_axis.scaling.max = 100
    chart.y_axis.scaling.min = 0
    chart.y_axis.scaling.max = 130

    xref = Reference(ws, min_col=8, min_row=5, max_row=31)
    yref = Reference(ws, min_col=9, min_row=4, max_row=31)
    serie = Series(yref, xref, title_from_data=True)
    serie.marker.symbol = 'none'
    chart.series.append(serie)
    for column in (4,):
        pass
    ws.add_chart(chart, 'K3')

    for column, width in zip('ABCDEFGHI',
                             (34, 14, 14, 14, 14, 14, 3, 10, 14)):
        ws.column_dimensions[column].width = width
    return ws


def build_models_sheet(wb):
    ws = wb.create_sheet('Модели')
    ws['A1'] = 'Модели для инструмента «Поиск решения» (вкладка Данные)'
    ws['A1'].font = Font(name='Times New Roman', size=14, bold=True)
    ws.merge_cells('A1:F1')

    ws['A2'] = ('Для каждой модели: Данные → Поиск решения → '
                'указать целевую ячейку (максимум/минимум), изменяя B4:D4, '
                'добавить ограничения; «Сделать переменные '
                'неотрицательными», метод решения – «Симплекс-метод».')
    ws['A2'].alignment = LEFT
    ws.merge_cells('A2:J2')

    headers = ['Модель', 'F₁ (прибыль)', 'F₂ (цена)', 'F₃ (трудоёмкость)']
    for index, text in enumerate(headers, start=1):
        ws.cell(row=3, column=index, value=text)
    style(ws, 'A3:E3', font=BOLD, fill=HEAD_FILL)

    # общий блок переменных под каждую модель: строки 4..8
    models = [
        ('а) уступки: max F₂ при F₁ ≥ 1600; x₃ ≥ 30', 'MAX F2',
         'F1 >= 1600; x3 >= 30'),
        ('б) ведущий: max F₁ при F₂ ≥ 2400; F₃ ≤ 1600; x₃ ≥ 30', 'MAX F1',
         'F2 >= 2400; F3 <= 1600; x3 >= 30'),
        ('в) отклонения: max d при Fⱼ ≥ d·Fⱼmax; x₁ ≥ 20; x₃ ≥ 30',
         'MAX d', 'F1 >= d*2180; F2 >= d*3450; F3 >= d*2125; x1 >= 20; x3 >= 30'),
        ('г) минимакс: min R при Fⱼ ≥ Fⱼmax(1 − R); x₃ ≥ 40',
         'MIN R', 'F1 >= 2180*(1-R); F2 >= 3450*(1-R); F3 >= 2125*(1-R); x3 >= 40'),
    ]
    ws['G3'] = 'Целевая ячейка'
    ws['H3'] = 'Ограничения'
    style(ws, 'G3:H3', font=BOLD, fill=HEAD_FILL)
    for index, (name, target, constraints) in enumerate(models, start=4):
        ws.cell(row=index, column=1, value=name)
        ws.cell(row=index, column=7, value=target)
        ws.cell(row=index, column=8, value=constraints)
    style(ws, 'A4:A7', align=LEFT)
    style(ws, 'G4:H7', align=LEFT)

    # рабочая область одной модели (для ручной проверки в Excel)
    start = 10
    ws.cell(row=start, column=1, value='Рабочая область модели (пример: вариант в)')
    ws.cell(row=start, column=1).font = BOLD
    labels = ['Переменная', 'Значение', 'Коэффициенты F₁', 'Коэффициенты F₂',
              'Коэффициенты F₃']
    for index, text in enumerate(labels, start=1):
        ws.cell(row=start + 1, column=index, value=text)
    style(ws, f'A{start+1}:E{start+1}', font=BOLD, fill=HEAD_FILL)
    data = [
        ['x₁', 52.1024, 22, 24, 20],
        ['x₂', 0, 12, 16, 10],
        ['x₃', 71.8464, 14, 30, 15],
        ['d', 0.9872, None, None, None],
    ]
    for r, row in enumerate(data, start=start + 2):
        for c, value in enumerate(row, start=1):
            ws.cell(row=r, column=c, value=value)
    style(ws, f'A{start+2}:E{start+5}')
    r0 = start + 6
    ws.cell(row=r0, column=1, value='Итог')
    ws.cell(row=r0, column=2, value='=B12*B13+B13*C13+B13*D13')
    ws.cell(row=r0, column=3, value='=SUMPRODUCT(B13:B15,C13:C15)')
    ws.cell(row=r0, column=4, value='=SUMPRODUCT(B13:B15,D13:D15)')
    ws.cell(row=r0, column=5, value='=SUMPRODUCT(B13:B15,E13:E15)')
    style(ws, f'A{r0}:E{r0}', font=BOLD, fill=KEY_FILL)

    ws.column_dimensions['A'].width = 46
    ws.column_dimensions['B'].width = 16
    ws.column_dimensions['C'].width = 16
    ws.column_dimensions['D'].width = 16
    ws.column_dimensions['E'].width = 16
    ws.column_dimensions['G'].width = 16
    ws.column_dimensions['H'].width = 60
    return ws


def main():
    wb = Workbook()
    build_data_sheet(wb)
    build_plot_sheet(wb)
    build_models_sheet(wb)
    wb.save(OUT)
    print('сохранено:', OUT)


if __name__ == '__main__':
    main()
