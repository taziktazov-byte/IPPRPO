# -*- coding: utf-8 -*-
"""Общие блоки отчёта: титульный лист, введение, заключение, список источников."""

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

import report_lib as rl

# Данные для титульного листа (образец кафедры). При необходимости
# правятся в одном месте — пересобрать: python3 docs/build_all.py
TITLE = {
    'ministry1': 'МИНИСТЕРСТВО ОБРАЗОВАНИЯ РЕСПУБЛИКИ БЕЛАРУСЬ',
    'ministry2': 'УЧРЕЖДЕНИЕ ОБРАЗОВАНИЯ',
    'university': '«ПОЛЕССКИЙ ГОСУДАРСТВЕННЫЙ УНИВЕРСИТЕТ»',
    'faculty': 'Факультет инженерный',
    'chair': 'Кафедра информационных технологий и интеллектуальных систем',
    'speciality': 'Специальность информационные системы и технологии',
    'specialization': 'Специализация информационные технологии финансово-кредитной системы',
    'student_group': 'Студент специальности информационные системы\n'
                     'и технологии 3 курс, группа 24ИП-3',
    'student_name': 'С.В. Антипов',
    'teacher_role': 'Научный руководитель:\nАссистент',
    'teacher_name': 'А.В. Лемешевский',
    'city': 'ПИНСК',
    'year': '2026',
}


def _centered(doc, text, size=14, bold=False, spacing=1.0):
    paragraph = doc.add_paragraph()
    pf = paragraph.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf.line_spacing = spacing
    lines = text.split('\n')
    for index, line in enumerate(lines):
        run = paragraph.add_run(line)
        run.font.name = rl.FONT
        run.font.size = Pt(size)
        run.font.bold = bold
        if index < len(lines) - 1:
            run.add_break()
    return paragraph


def _spacer(doc, count=1):
    for _ in range(count):
        paragraph = doc.add_paragraph()
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.paragraph_format.line_spacing = 1.0
        run = paragraph.add_run('')
        run.font.size = Pt(14)


def _aligned(doc, text, alignment=WD_ALIGN_PARAGRAPH.LEFT, left_indent=0.0,
             size=14, bold=False, spacing=1.0):
    paragraph = doc.add_paragraph()
    pf = paragraph.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.left_indent = Cm(left_indent)
    pf.alignment = alignment
    pf.line_spacing = spacing
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    lines = text.split('\n')
    for index, line in enumerate(lines):
        run = paragraph.add_run(line)
        run.font.name = rl.FONT
        run.font.size = Pt(size)
        run.font.bold = bold
        if index < len(lines) - 1:
            run.add_break()
    return paragraph


def _signature_block(doc, role, name, date='«____» ______________ 2026'):
    """Строка подписи: роль слева, линия для подписи, ФИО и дата справа."""
    from docx.enum.table import WD_ALIGN_VERTICAL

    table = doc.add_table(rows=1, cols=3)
    table.autofit = False
    for cell, width in zip(table.rows[0].cells, (7.4, 3.8, 5.3)):
        cell.width = Cm(width)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    def write(cell, text, alignment=WD_ALIGN_PARAGRAPH.LEFT, size=13,
              spacing=1.0):
        cell.text = ''
        paragraph = cell.paragraphs[0]
        pf = paragraph.paragraph_format
        pf.first_line_indent = Cm(0)
        pf.line_spacing = spacing
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.alignment = alignment
        lines = text.split('\n')
        for index, line in enumerate(lines):
            run = paragraph.add_run(line)
            run.font.name = rl.FONT
            run.font.size = Pt(size)
            if index < len(lines) - 1:
                run.add_break()

    write(table.rows[0].cells[0], role)
    write(table.rows[0].cells[1], '________________',
          WD_ALIGN_PARAGRAPH.CENTER)
    write(table.rows[0].cells[2], name + '\n' + date, size=12)

    caption = doc.add_paragraph()
    pf = caption.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.left_indent = Cm(7.6)
    pf.line_spacing = 1.0
    pf.space_before = Pt(2)
    pf.space_after = Pt(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = caption.add_run('(подпись)')
    run.font.name = rl.FONT
    run.font.size = Pt(9)


def title_page(doc, lab_number, lab_title):
    """Титульный лист по образцу кафедры ИТиИС ПолесГУ."""
    _centered(doc, TITLE['ministry1'], size=14, bold=True)
    _centered(doc, TITLE['ministry2'], size=14, bold=True)
    _centered(doc, TITLE['university'], size=14, bold=True)
    _spacer(doc, 2)

    info = '\n'.join([
        TITLE['faculty'],
        TITLE['chair'],
        TITLE['speciality'],
        TITLE['specialization'],
    ])
    _aligned(doc, info, size=13)

    _spacer(doc, 6)
    _centered(doc, f'Отчет по лабораторной работе №{lab_number}', size=14,
              bold=True)

    _spacer(doc, 9)
    _signature_block(doc, TITLE['student_group'], TITLE['student_name'])
    _spacer(doc, 1)
    _signature_block(doc, TITLE['teacher_role'], TITLE['teacher_name'])

    _spacer(doc, 5)
    _centered(doc, f'{TITLE["city"]} {TITLE["year"]}', size=14)


def introduction(doc, goal, tasks, relevance=None):
    """ВВЕДЕНИЕ: цель, задачи."""
    rl.h1(doc, 'Введение')
    if relevance:
        rl.p(doc, relevance)
    rl.p(doc, f'**Цель работы** – {goal.rstrip(".")}.')
    rl.p(doc, 'Для достижения поставленной цели необходимо решить '
              'следующие задачи:')
    for index, task in enumerate(tasks, start=1):
        end = '.' if index == len(tasks) else ';'
        rl.bullet(doc, f'{index}) {task.rstrip(".;")}' + end)


def conclusion(doc, paragraphs):
    rl.h1(doc, 'Заключение')
    for text in paragraphs:
        rl.p(doc, text)


DEFAULT_SOURCES = [
    'Microsoft. Документация по MSBuild [Электронный ресурс]. – Режим доступа: '
    'https://learn.microsoft.com/ru-ru/visualstudio/msbuild/msbuild. – Дата доступа: 20.11.2026.',
    'Microsoft. Руководство по xUnit в .NET [Электронный ресурс]. – Режим доступа: '
    'https://learn.microsoft.com/ru-ru/dotnet/core/testing/unit-testing-with-dotnet-test. – '
    'Дата доступа: 20.11.2026.',
    'NUnit Documentation [Электронный ресурс]. – Режим доступа: https://docs.nunit.org/. – '
    'Дата доступа: 20.11.2026.',
    'Moq: the most popular and friendly mocking framework for .NET [Электронный ресурс]. – '
    'Режим доступа: https://github.com/devlooped/moq. – Дата доступа: 20.11.2026.',
    'SonarSource. SonarQube Documentation [Электронный ресурс]. – Режим доступа: '
    'https://docs.sonarsource.com/sonarqube/latest/. – Дата доступа: 20.11.2026.',
    'SonarSource. SonarScanner for .NET [Электронный ресурс]. – Режим доступа: '
    'https://docs.sonarsource.com/sonarqube/latest/analyzing-source-code/scanners/'
    'sonarscanner-for-msbuild/. – Дата доступа: 20.11.2026.',
]


def sources(doc, items=None):
    rl.h1(doc, 'Список использованных источников')
    for index, item in enumerate(items or DEFAULT_SOURCES, start=1):
        paragraph = doc.add_paragraph()
        pf = paragraph.paragraph_format
        pf.first_line_indent = Cm(1.25)
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run = paragraph.add_run(f'{index}. {item}')
        run.font.name = rl.FONT
        run.font.size = Pt(14)
