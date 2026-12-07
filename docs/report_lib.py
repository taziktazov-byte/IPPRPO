# -*- coding: utf-8 -*-
"""Библиотека оформления отчётов по требованиям к оформлению (раздел 4).

Реализованы: формат А4, поля 2,5/2/3/1,5 см, Times New Roman 14 pt,
межстрочный интервал «полуторный», выравнивание по ширине, отступ первой
строки 1,25 см, запрет висячих строк; три уровня заголовков (4.1.5);
таблицы с названием вида «Таблица 1.1 – Название» (4.2.3);
формулы с номером справа в круглых скобках (4.4.5);
нумерация страниц снизу по центру, начиная со страницы с введением (4.5.1);
приложения с надписью «ПРИЛОЖЕНИЕ N» в правом верхнем углу (4.6.2).
"""

import re

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = 'Times New Roman'
MONO = 'Courier New'

# Ширина полосы набора: 210 - 30 - 15 = 165 мм = 16,5 см
TEXT_WIDTH_CM = 16.5


# --------------------------------------------------------------------------- #
#  Служебные функции
# --------------------------------------------------------------------------- #
def _set_run_fonts(run, name=FONT, size=None, bold=None, italic=None,
                   color=RGBColor(0, 0, 0)):
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts')
        rpr.append(rfonts)
    for attr in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rfonts.set(qn(attr), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    run.font.color.rgb = color


def _style_fonts(style, name=FONT):
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts')
        rpr.append(rfonts)
    for attr in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rfonts.set(qn(attr), name)


def _strip_theme_fonts(doc):
    """Убирает ссылки на theme-шрифты, чтобы везде был именно Times New Roman."""
    theme_attrs = ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme')
    part = doc.styles.element
    for rfonts in part.iter(qn('w:rFonts')):
        for attr in theme_attrs:
            if qn(attr) in rfonts.attrib:
                del rfonts.attrib[qn(attr)]
    defaults = part.find(qn('w:docDefaults'))
    if defaults is not None:
        for rfonts in defaults.iter(qn('w:rFonts')):
            for attr in theme_attrs:
                if qn(attr) in rfonts.attrib:
                    del rfonts.attrib[qn(attr)]


def _no_hyphenation(doc):
    """Отключает автоматический перенос слов во всём документе (4.1.5)."""
    settings = doc.settings.element
    for tag in ('w:autoHyphenation', 'w:hyphenationZone', 'w:doNotHyphenateCaps'):
        for el in settings.findall(qn(tag)):
            settings.remove(el)
    auto = OxmlElement('w:autoHyphenation')
    auto.set(qn('w:val'), 'false')
    settings.append(auto)


def _add_field(paragraph, instruction, placeholder='1', size=14):
    """Вставляет поле Word (PAGE, TOC) в абзац."""
    run = paragraph.add_run()
    _set_run_fonts(run, size=size)
    begin = OxmlElement('w:fldChar')
    begin.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = instruction
    separate = OxmlElement('w:fldChar')
    separate.set(qn('w:fldCharType'), 'separate')
    text = OxmlElement('w:t')
    text.text = placeholder
    end = OxmlElement('w:fldChar')
    end.set(qn('w:fldCharType'), 'end')
    for el in (begin, instr, separate, text, end):
        run._r.append(el)


def _configure_section(section):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(1.5)
    section.header_distance = Cm(2.5)
    section.footer_distance = Cm(2.0)
    section.gutter = Cm(0)
    section.different_first_page_header_footer = False


# --------------------------------------------------------------------------- #
#  Документ и стили
# --------------------------------------------------------------------------- #
def create_document() -> Document:
    doc = Document()
    _configure_section(doc.sections[0])
    _no_hyphenation(doc)

    styles = doc.styles

    normal = styles['Normal']
    _style_fonts(normal)
    normal.font.name = FONT
    normal.font.size = Pt(14)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    pf = normal.paragraph_format
    pf.line_spacing = 1.5               # «полуторный»
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.first_line_indent = Cm(1.25)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.widow_control = True             # запрет висячих строк

    h1 = styles['Heading 1']
    _style_fonts(h1)
    h1.font.size = Pt(16)
    h1.font.bold = True
    h1.font.italic = False
    h1.font.color.rgb = RGBColor(0, 0, 0)
    pf = h1.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf.line_spacing = 1.0               # одинарный
    pf.space_before = Pt(6)
    pf.space_after = Pt(9)
    pf.keep_with_next = True
    pf.keep_together = True

    for name in ('Heading 2', 'Heading 3'):
        style = styles[name]
        _style_fonts(style)
        style.font.size = Pt(14)
        style.font.bold = True
        style.font.italic = False
        style.font.color.rgb = RGBColor(0, 0, 0)
        pf = style.paragraph_format
        pf.first_line_indent = Cm(1.25)
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf.line_spacing = 1.5
        pf.space_before = Pt(9)
        pf.space_after = Pt(6)
        pf.keep_with_next = True
        pf.keep_together = True         # не разрывать абзац

    for name in ('Caption',):
        if name in [s.name for s in styles]:
            styles[name].font.name = FONT

    _strip_theme_fonts(doc)
    doc.core_properties.language = 'ru-RU'
    return doc


def enable_page_numbers_from_here(doc):
    """Новый раздел с нумерацией страниц снизу по центру (4.5.1)."""
    section = doc.add_section(WD_SECTION.NEW_PAGE)
    _configure_section(section)
    section.footer.is_linked_to_previous = False
    paragraph = section.footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.line_spacing = 1.0
    _add_field(paragraph, ' PAGE ', '1')
    return section


# --------------------------------------------------------------------------- #
#  Абзацы
# --------------------------------------------------------------------------- #
def h1(doc, text, new_page=True):
    """Заголовок 1: 16 pt, полужирный, прописные, по центру (4.1.5)."""
    if new_page:
        doc.add_page_break()
    paragraph = doc.add_paragraph(style='Heading 1')
    run = paragraph.add_run(text.upper())
    _set_run_fonts(run, size=16, bold=True)
    return paragraph


def h2(doc, text):
    paragraph = doc.add_paragraph(style='Heading 2')
    run = paragraph.add_run(text)
    _set_run_fonts(run, size=14, bold=True)
    return paragraph


def h3(doc, text):
    paragraph = doc.add_paragraph(style='Heading 3')
    run = paragraph.add_run(text)
    _set_run_fonts(run, size=14, bold=True)
    return paragraph


def p(doc, text, bold_parts=True):
    """Основной текст: 14 pt, 1,5, по ширине, отступ 1,25 (4.1.6).

    Фрагменты, заключённые в **...**, выводятся полужирным.
    """
    paragraph = doc.add_paragraph()
    if bold_parts:
        for chunk in re.split(r'(\*\*.+?\*\*)', text):
            if not chunk:
                continue
            if chunk.startswith('**') and chunk.endswith('**'):
                run = paragraph.add_run(chunk[2:-2])
                _set_run_fonts(run, size=14, bold=True)
            else:
                run = paragraph.add_run(chunk)
                _set_run_fonts(run, size=14)
    else:
        run = paragraph.add_run(text)
        _set_run_fonts(run, size=14)
    return paragraph


def p_plain(doc, text, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, bold=False):
    """Основной текст без абзацного отступа (4.1.7)."""
    paragraph = doc.add_paragraph()
    pf = paragraph.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = alignment
    run = paragraph.add_run(text)
    _set_run_fonts(run, size=14, bold=bold)
    return paragraph


def bullet(doc, text):
    """Перечисление с абзацного отступа (4.5.5): «– текст;»."""
    paragraph = doc.add_paragraph()
    pf = paragraph.paragraph_format
    pf.first_line_indent = Cm(1.25)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = paragraph.add_run(text)
    _set_run_fonts(run, size=14)
    return paragraph


def formula(doc, expression, number=None):
    """Формула по центру, номер справа в круглых скобках (4.4.5)."""
    paragraph = doc.add_paragraph()
    pf = paragraph.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.space_before = Pt(6)
    pf.space_after = Pt(6)
    pf.tab_stops.add_tab_stop(Cm(TEXT_WIDTH_CM / 2), WD_TAB_ALIGNMENT.CENTER)
    pf.tab_stops.add_tab_stop(Cm(TEXT_WIDTH_CM), WD_TAB_ALIGNMENT.RIGHT)
    run = paragraph.add_run('\t')
    _set_run_fonts(run, size=14)
    run = paragraph.add_run(expression)
    _set_run_fonts(run, size=14, italic=True)
    if number:
        run = paragraph.add_run('\t(' + number + ')')
        _set_run_fonts(run, size=14)
    return paragraph


def formula_explanation(doc, lines):
    """Пояснение «где ...» — каждая строка с новой строки, без отступа (4.4.2)."""
    for index, line in enumerate(lines):
        paragraph = doc.add_paragraph()
        pf = paragraph.paragraph_format
        pf.first_line_indent = Cm(0)
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        text = ('где ' + line) if index == 0 else line
        text = text.rstrip('.') + ';' if index < len(lines) - 1 else text.rstrip('.') + '.'
        run = paragraph.add_run(text)
        _set_run_fonts(run, size=14)


# --------------------------------------------------------------------------- #
#  Таблицы (4.2)
# --------------------------------------------------------------------------- #
def table(doc, caption, header, rows, number=None, font_size=12,
          align_center_cols=None, widths=None):
    cap = doc.add_paragraph()
    pf = cap.paragraph_format
    pf.first_line_indent = Cm(1.25)
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.space_before = Pt(6)
    pf.space_after = Pt(3)
    pf.keep_with_next = True
    pf.line_spacing = 1.0
    prefix = f'Таблица {number} – ' if number else ''
    run = cap.add_run(prefix + caption)
    _set_run_fonts(run, size=14)

    table_obj = doc.add_table(rows=1, cols=len(header))
    table_obj.style = 'Table Grid'
    table_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_obj.autofit = True

    def fill_cell(cell, text, bold=False, center=False):
        cell.text = ''
        paragraph = cell.paragraphs[0]
        pf = paragraph.paragraph_format
        pf.first_line_indent = Cm(0)
        pf.line_spacing = 1.0
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
        for line_index, line in enumerate(str(text).split('\n')):
            run = paragraph.add_run(line)
            _set_run_fonts(run, size=font_size, bold=bold)
            if line_index < len(str(text).split('\n')) - 1:
                run.add_break(WD_BREAK.LINE)

    for index, title in enumerate(header):
        fill_cell(table_obj.rows[0].cells[index], title, bold=True, center=True)

    center_cols = set(align_center_cols or [])
    for row in rows:
        cells = table_obj.add_row().cells
        for index, value in enumerate(row):
            fill_cell(cells[index], value, center=index in center_cols)

    if widths:
        for row in table_obj.rows:
            for index, width in enumerate(widths):
                row.cells[index].width = Cm(width)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.first_line_indent = Cm(0)
    spacer.paragraph_format.space_after = Pt(6)
    spacer.paragraph_format.line_spacing = 1.0
    return table_obj


# --------------------------------------------------------------------------- #
#  Листинги и приложения
# --------------------------------------------------------------------------- #
def listing(doc, code, size=None):
    """Листинг моноширинным шрифтом в пределах полосы набора.

    Кегль подбирается автоматически: Courier New имеет ширину знака 0,6 em,
    поэтому для полосы 16,3 см максимальный кегль равен 770 / (длина строки).
    """
    lines = code.rstrip('\n').split('\n')
    longest = max((len(line) for line in lines), default=0)
    if size is None:
        size = min(9.0, 770.0 / max(longest, 1))
        size = max(7.0, int(size * 2) / 2.0)      # шаг 0,5 pt
    paragraph = doc.add_paragraph()
    pf = paragraph.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf.line_spacing = 1.0
    pf.space_before = Pt(3)
    pf.space_after = Pt(6)
    pf.left_indent = Cm(0)
    for index, line in enumerate(lines):
        run = paragraph.add_run(line)
        _set_run_fonts(run, name=MONO, size=size)
        if index < len(lines) - 1:
            run.add_break(WD_BREAK.LINE)
    return paragraph


def appendix(doc, number, title, blocks):
    """Приложение: «ПРИЛОЖЕНИЕ N» справа сверху + заголовок по центру (4.6.2)."""
    doc.add_page_break()

    label = doc.add_paragraph()
    pf = label.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pf.line_spacing = 1.0
    pf.space_after = Pt(6)
    run = label.add_run(f'ПРИЛОЖЕНИЕ {number}')
    _set_run_fonts(run, size=14)

    title_paragraph = doc.add_paragraph()
    pf = title_paragraph.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf.line_spacing = 1.0
    pf.space_after = Pt(9)
    run = title_paragraph.add_run(title)
    _set_run_fonts(run, size=14)

    for filename, code in blocks:
        if filename:
            caption = doc.add_paragraph()
            pf = caption.paragraph_format
            pf.first_line_indent = Cm(0)
            pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
            pf.line_spacing = 1.0
            pf.space_before = Pt(6)
            pf.space_after = Pt(0)
            pf.keep_with_next = True
            run = caption.add_run(filename)
            _set_run_fonts(run, size=12, italic=True)
        listing(doc, code)


def toc(doc):
    """Поле «Содержание»: обновляется в Word по F9 / Ctrl+A, F9."""
    heading = doc.add_paragraph(style='Heading 1')
    run = heading.add_run('СОДЕРЖАНИЕ')
    _set_run_fonts(run, size=16, bold=True)

    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.paragraph_format.line_spacing = 1.5
    _add_field(paragraph, ' TOC \\o "1-3" \\h \\z \\u ',
               placeholder='Содержание обновляется в Word: выделить всё (Ctrl+A) и нажать F9')
    return paragraph

def figure(doc, image_path, caption, number=None, width_cm=14.0):
    """Рисунок по центру и подпись под ним (4.3.4): «Рисунок N.N – Название»."""
    paragraph = doc.add_paragraph()
    pf = paragraph.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf.line_spacing = 1.0
    pf.space_before = Pt(6)
    pf.space_after = Pt(3)
    pf.keep_with_next = True
    run = paragraph.add_run()
    run.add_picture(image_path, width=Cm(width_cm))

    cap = doc.add_paragraph()
    pf = cap.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf.line_spacing = 1.0
    pf.space_before = Pt(0)
    pf.space_after = Pt(9)
    prefix = f'Рисунок {number} – ' if number else ''
    run = cap.add_run(prefix + caption)
    _set_run_fonts(run, size=14)
    return cap
