# ИППРПО — лабораторные работы №4, №6, №7 (вариант 2)

В репозитории три лабораторные работы. Все выполнены **по варианту 2**.

| Лабораторная | Тема | Задание варианта 2 | Реализация |
|---|---|---|---|
| [№4](Lab4-MSBuild/README.md) | MSBuild, настройка сборки C#-проекта | Условие в `.csproj`: при `Debug` выводится одно сообщение, при `Release` — другое | `Lab4-MSBuild/MSBuildExample` |
| [№6](Lab6-UnitTests/README.md) | Юнит-тесты в C# (xUnit, NUnit, Moq) | `TemperatureConverter.CelsiusToFahrenheit` — корректность и граничные значения | `Lab6-UnitTests/MyApp` + два тестовых проекта |
| [№7](Lab7-CodeQuality/README.md) | Анализ качества кода (SonarQube) | Установка SonarQube, проект с классами и тестами, полный анализ SonarScanner, отчёт | `Lab7-CodeQuality/MyApp` + `docker-compose.yml`, `run-sonar.sh` |
| Задача 2.4 | Многокритериальная оптимизация (4 метода) | План производства по прибыли, цене и трудоёмкости | `Задача-2.4/solve_task.py` + отчёт |

## Отчёты по лабораторным работам

Готовые отчёты в формате .docx лежат в папке [`Отчёты`](Отчёты):

- `Отчет по лабораторной работе №4 (вариант 2).docx`
- `Отчет по лабораторной работе №6 (вариант 2).docx`
- `Отчет по лабораторной работе №7 (вариант 2).docx`
- `Отчет по задаче 2.4 (многокритериальная оптимизация).docx`

Оформление выполнено по требованиям: формат А4, поля 2,5 / 2,0 / 3,0 / 1,5 см,
Times New Roman 14 pt, межстрочный интервал «полуторный», выравнивание по ширине,
отступ первой строки 1,25 см, нумерация страниц снизу по центру начиная со
страницы с введением, таблицы с названием «Таблица N.N – ...», формулы
с номером справа, листинги — в приложениях.

После открытия файла в Word нажмите Ctrl+A, затем F9 — обновится
поле «Содержание» (номера страниц). Титульный лист содержит поля для
заполнения: кафедра, дисциплина, группа, ФИО студента и преподавателя.

Отчёты генерируются скриптами из папки [`docs`](docs):

```bash
pip install python-docx
python3 docs/build_all.py
```

- `docs/report_lib.py` — оформление по требованиям (стили, таблицы, формулы,
  листинги, приложения, нумерация страниц);
- `docs/common.py` — титульный лист, введение, заключение, список источников;
- `docs/build_lab4.py`, `docs/build_lab6.py`, `docs/build_lab7.py` — тексты отчётов.

## Быстрый старт

Нужен [.NET SDK 8.0](https://dotnet.microsoft.com/download) (для лаб. 4 и 6)
и Docker (только для лаб. 7).

```bash
# Лабораторная №4 — сборка в двух конфигурациях
cd Lab4-MSBuild/MSBuildExample
dotnet build -c Debug      # "Сборка в режиме Debug: ..."
dotnet build -c Release    # "Сборка в режиме Release: ..."
dotnet run   -c Debug

# Лабораторная №6 — тесты
cd ../../Lab6-UnitTests
dotnet test MyApp.sln

# Лабораторная №7 — тесты + анализ в SonarQube
cd ../Lab7-CodeQuality
docker compose up -d
dotnet test MyApp.sln
export SONAR_TOKEN=<токен из SonarQube>
./run-sonar.sh
```

## Что именно сделано в варианте 2

### Лабораторная №4
Свойства `BuildMessage` определяются с условием по `$(Configuration)`
(Debug / Release и «страховочная» ветка для прочих конфигураций), а таргет
`ShowConfigurationMessage` печатает его с `Importance="high"` перед `CoreCompile`.
Дополнительно Debug и Release различаются символами `DEBUG_BUILD`/`RELEASE_BUILD`,
оптимизацией и `TreatWarningsAsErrors`.

### Лабораторная №6
`TemperatureConverter.CelsiusToFahrenheit` по формуле `F = C × 9/5 + 32`
с валидацией: `NaN` → `ArgumentException`, температура ниже абсолютного нуля
(−273.15 °C) → `ArgumentOutOfRangeException`. Тесты (одинаковые на xUnit и NUnit)
покрывают эталонные точки 0/100/−40/37 °C, ровно граничное значение −273.15 °C,
выход за границу, некорректный ввод, табличные значения, обратное преобразование
и round-trip. Сравнение `double` — с допуском `1e-10`. Moq использован для
проверки логирования в `StringProcessor`.

### Лабораторная №7
Проект `MyApp` с четырьмя классами (конвертер температур, статистика, проверка
пароля, валидатор заказов с двумя зависимостями) и 40+ тестами xUnit.
SonarQube поднимается `docker-compose.yml` (Community + PostgreSQL),
параметры проекта — в `sonar-project.properties`, полный цикл
`begin → build → end` с покрытием coverlet — в `run-sonar.sh`.
