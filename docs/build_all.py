# -*- coding: utf-8 -*-
"""Сборка всех трёх отчётов.

Использование:
    python3 docs/build_all.py

Требуется пакет python-docx:  pip install python-docx
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import build_lab4
import build_lab6
import build_lab7
import build_task24

if __name__ == '__main__':
    for module in (build_lab4, build_lab6, build_lab7, build_task24):
        print('собран:', module.build())
