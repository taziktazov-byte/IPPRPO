# -*- coding: utf-8 -*-
"""Решение задачи 2.4: выбор плана производства тремя критериями.

Исходные данные (табл. 2.3 методических указаний):
    расход ресурсов на единицу продукции A (3x3), запасы ресурсов b,
    прибыль на единицу p, оптовая цена на единицу c, трудоёмкость на единицу t.

Требуется: три вида продукции, x3 >= 30; найти план x = (x1, x2, x3)
четырьмя методами многокритериальной оптимизации:
    а) последовательных уступок (прибыль -> цена -> трудоёмкость,
       уступки 580 и 1090);
    б) ведущего критерия (максимум прибыли при цене >= 2400
       и трудоёмкости <= 1600);
    в) равных и наименьших относительных отклонений (x1 >= 20);
    г) минимакса (x3 >= 40).

Запуск:  pip install numpy scipy  &&  python3 solve_task.py
"""

import numpy as np
from scipy.optimize import linprog

# --- исходные данные ------------------------------------------------------- #
A = np.array([[2.0, 4.0, 4.0],      # ресурс 1
              [3.0, 2.0, 2.0],      # ресурс 2
              [4.0, 5.0, 3.0]])     # ресурс 3
B = np.array([400.0, 300.0, 500.0])

PROFIT = np.array([22.0, 12.0, 14.0])     # прибыль, F1
PRICE = np.array([24.0, 16.0, 30.0])      # оптовая цена, F2
LABOUR = np.array([20.0, 10.0, 15.0])     # трудоёмкость, F3
CRITERIA = (PROFIT, PRICE, LABOUR)
NAMES = ('F1 (прибыль)', 'F2 (цена)', 'F3 (трудоёмкость)')


def maximise(c, extra_ub=None, bounds=None):
    """max c'x при A x <= B и дополнительных ограничениях extra_ub."""
    a_ub, b_ub = A, B
    if extra_ub is not None:
        a_ub = np.vstack([a_ub, extra_ub[0]])
        b_ub = np.concatenate([b_ub, extra_ub[1]])
    result = linprog(-c, A_ub=a_ub, b_ub=b_ub,
                     bounds=bounds or [(0, None)] * 3, method='highs')
    if result.status != 0:
        raise RuntimeError(result.message)
    return result.x, -result.fun


def report(label, x, extra=''):
    values = [float(c @ x) for c in CRITERIA]
    resources = [float(v) for v in (A @ x)]
    print(f'{label}: x = ({x[0]:.4f}; {x[1]:.4f}; {x[2]:.4f})')
    print('   F1 = {:10.4f}   F2 = {:10.4f}   F3 = {:10.4f}'.format(*values))
    print('   ресурсы: {:.2f} / {:.2f} / {:.2f}'.format(*resources) + extra)
    return values


if __name__ == '__main__':
    base = [(0, None), (0, None), (30, None)]      # x3 >= 30

    print('=== максимальные значения критериев (x3 >= 30) ===')
    optimum = []
    for name, c in zip(NAMES, CRITERIA):
        x, value = maximise(c, bounds=base)
        optimum.append(value)
        print(f'{name}: max = {value:.2f} при x = '
              f'({x[0]:.2f}; {x[1]:.2f}; {x[2]:.2f})')

    print('\n=== а) метод последовательных уступок ===')
    limit1 = optimum[0] - 580
    print(f'шаг 1: F1 >= {limit1:.2f}')
    x2, value2 = maximise(PRICE, (-PROFIT.reshape(1, -1), np.array([-limit1])),
                          base)
    print(f'шаг 2: max F2 = {value2:.2f} при x = ({x2[0]:.2f}; '
          f'{x2[1]:.2f}; {x2[2]:.2f})')
    limit2 = value2 - 1090
    print(f'       F2 >= {limit2:.2f}')
    x_a, _ = maximise(LABOUR,
                      (np.vstack([-PROFIT, -PRICE]),
                       np.array([-limit1, -limit2])), base)
    report('шаг 3 (ответ)', x_a)

    print('\n=== б) метод ведущего критерия ===')
    x_b, _ = maximise(PROFIT,
                      (np.vstack([-PRICE, LABOUR]),
                       np.array([-2400.0, 1600.0])), base)
    report('ответ', x_b)

    print('\n=== в) равных и наименьших относительных отклонений (x1 >= 20) ===')
    bounds_v = [(20, None), (0, None), (30, None), (0, 1)]
    rows = [[A[i, 0], A[i, 1], A[i, 2], 0.0] for i in range(3)]
    for c, fmax in zip(CRITERIA, optimum):
        rows.append([-c[0], -c[1], -c[2], fmax])
    result = linprog(np.array([0, 0, 0, -1.0]),
                     A_ub=np.array(rows),
                     b_ub=np.array(list(B) + [0.0, 0.0, 0.0]),
                     bounds=bounds_v, method='highs')
    x_v = result.x[:3]
    report('ответ', x_v, f', d = {result.x[3]:.4f}')
    for name, c, fmax in zip(NAMES, CRITERIA, optimum):
        print(f'   отклонение {name}: '
              f'{100 * (1 - (c @ x_v) / fmax):.2f} %')

    print('\n=== г) метод минимакса (x3 >= 40) ===')
    bounds_g = [(0, None), (0, None), (40, None), (0, 1)]
    rows = [[A[i, 0], A[i, 1], A[i, 2], 0.0] for i in range(3)]
    for c, fmax in zip(CRITERIA, optimum):
        rows.append([-c[0], -c[1], -c[2], -fmax])
    result = linprog(np.array([0, 0, 0, 1.0]),
                     A_ub=np.array(rows),
                     b_ub=np.array(list(B) + [-v for v in optimum]),
                     bounds=bounds_g, method='highs')
    x_g = result.x[:3]
    report('ответ', x_g, f', R = {result.x[3]:.4f}')
    for name, c, fmax in zip(NAMES, CRITERIA, optimum):
        print(f'   отклонение {name}: '
              f'{100 * (1 - (c @ x_g) / fmax):.2f} %')

    print('\n=== проверка целочисленного округления варианта в/г ===')
    report('x = (52; 0; 72)', np.array([52.0, 0.0, 72.0]))
