# -*- coding: utf-8 -*-
"""Общие блоки отчёта: титульный лист, введение, заключение, список источников."""

from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

import report_lib as rl

# Данные для титульного листа. Поля с прочерками заполняются вручную
# (или подставляются в одном месте, если данные пришлют).
TITLE = {
    'ministry': 'МИНИСТЕРСТВО ОБРАЗОВАНИЯ РЕСПУБЛИКИ БЕЛАРУСЬ',
    'university': 'Учреждение образования\n«Полесский государственный университет»',
    'chair': 'Кафедра ______________________________',
    'discipline': '____________________________',
    'city': 'Пинск',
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


def title_page(doc, lab_number, lab_title):
    """Титульный лист отчёта по лабораторной работе."""
    _centered(doc, TITLE['ministry'], size=14)
    _centered(doc, TITLE['university'], size=14)
    _centered(doc, TITLE['chair'], size=14)
    _spacer(doc, 3)
    _centered(doc, 'ОТЧЁТ', size=16, bold=True)
    _centered(doc, f'по лабораторной работе № {lab_number}', size=14)
    _centered(doc, f'по дисциплине «{TITLE["discipline"]}»', size=14)
    _centered(doc, 'на тему:', size=14)
    _centered(doc, lab_title, size=14, bold=True)
    _spacer(doc, 4)

    left = doc.add_paragraph()
    pf = left.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.left_indent = Cm(rl.TEXT_WIDTH_CM / 2)
    pf.line_spacing = 1.5
    for line in ('Выполнил:', 'студент группы ____________',
                 '____________________________', '',
                 'Проверил:', '____________________________'):
        run = left.add_run(line)
        run.font.name = rl.FONT
        run.font.size = Pt(14)
        if line != '____________________________':
            run.add_break()

    _spacer(doc, 4)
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
