# Лабораторная работа №6 — юнит-тесты на xUnit и NUnit (вариант 2)

**Задание (вариант 2):** класс `TemperatureConverter.CelsiusToFahrenheit(double c)` —
проверить корректность и граничные значения (0 °C = 32 °F, 100 °C = 212 °F и др.).

## Структура

```
Lab6-UnitTests/
├── MyApp.sln
├── MyApp/                          # тестируемая библиотека классов
│   ├── Calculator.cs               # разминка из методички
│   ├── ILogger.cs                  # зависимость для моков
│   ├── StringProcessor.cs          # пример с Moq
│   └── TemperatureConverter.cs     # ВАРИАНТ 2
├── MyApp.xUnitTests/               # тесты на xUnit
│   ├── Calculator_xUnit_Tests.cs
│   ├── StringProcessor_xUnit_Tests.cs
│   └── TemperatureConverter_xUnit_Tests.cs
└── MyApp.NUnitTests/               # те же тесты на NUnit
    ├── Calculator_NUnit_Tests.cs
    ├── StringProcessor_NUnit_Tests.cs
    └── TemperatureConverter_NUnit_Tests.cs
```

## Тестируемый класс (вариант 2)

```csharp
public double CelsiusToFahrenheit(double celsius)
{
    if (double.IsNaN(celsius)) throw new ArgumentException(...);
    if (celsius < AbsoluteZeroCelsius) throw new ArgumentOutOfRangeException(...);
    return celsius * 9.0 / 5.0 + 32.0;
}
```

Формула: **F = C × 9/5 + 32**. Дополнительно реализовано обратное преобразование
`FahrenheitToCelsius`; бизнес-правило — температура ниже абсолютного нуля
(−273.15 °C) недопустима.

## Что покрыто тестами

| Группа | Проверки |
|---|---|
| Эталонные точки | 0 °C → 32 °F, 100 °C → 212 °F, −40 °C → −40 °F, 37 °C → 98.6 °F |
| Граница допустимого | −273.15 °C → −459.67 °F |
| Выход за границу | −273.16 °C → `ArgumentOutOfRangeException` |
| Некорректный ввод | `double.NaN` → `ArgumentException` |
| Табличные значения | `[Theory]/[InlineData]` (xUnit) и `[TestCase]` (NUnit): 0, 100, −40, 37, 20, 1000 °C |
| Обратное преобразование | 32 °F → 0 °C, 212 °F → 100 °C, −40 °F → −40 °C |
| Round-trip | C → F → C возвращает исходное значение (5 наборов) |
| Moq | `StringProcessor.IsPalindrome` логирует только для палиндрома, не логирует иначе; `Verify(..., Times.Once / Times.Never)` |

Сравнение `double` выполняется с допуском `1e-10` (`Assert.Equal(expected, actual, 10)`
в xUnit, `Is.EqualTo(...).Within(1e-10)` в NUnit) — иначе тесты на плавающей точке
будут «мигать».

## Запуск

```bash
cd Lab6-UnitTests

dotnet test MyApp.sln                     # все тесты (xUnit + NUnit)
dotnet test MyApp.xUnitTests              # только xUnit
dotnet test MyApp.NUnitTests              # только NUnit
```

Ожидаемый результат: все тесты зелёные (18 тестовых случаев в xUnit-проекте и
18 в NUnit-проекте с учётом параметризации).
