# Лабораторная работа №7 — SonarQube (вариант 2)

**Задание (вариант 2):**
1. Установить и настроить SonarQube на локальном компьютере.
2. Создать простой проект с классами и тестами.
3. Выполнить полный анализ кода с помощью SonarScanner.
4. Сделать скриншоты разделов Bugs, Vulnerabilities, Code Smells.
5. Сохранить отчёт и сделать выводы по качеству проекта.

Подробный разбор по шагам (установка, токен, begin/build/end, что смотреть
в интерфейсе, скриншоты, типовые ошибки) — в файле [КАК-ДЕЛАТЬ.md](КАК-ДЕЛАТЬ.md).
Скриншоты интерфейса снимаются после запуска на своей машине.

## Структура

```
Lab7-CodeQuality/
├── MyApp.sln                  # решение: библиотека + тесты
├── MyApp/                     # анализируемый проект
│   ├── TemperatureConverter.cs
│   ├── StatisticsService.cs
│   ├── PasswordStrengthChecker.cs
│   ├── OrderValidator.cs
│   ├── IOrderRepository.cs
│   └── ILogger.cs
├── MyApp.Tests/               # xUnit-тесты, дают покрытие > 90 %
├── sonar-project.properties   # параметры проекта для сканера
├── docker-compose.yml         # SonarQube Community + PostgreSQL
└── run-sonar.sh               # полный цикл: тесты → begin → build → end
```

## 1–2. Запуск SonarQube и проект

```bash
cd Lab7-CodeQuality
docker compose up -d            # UI: http://localhost:9000, admin / admin
dotnet test MyApp.sln           # проект и тесты собираются и проходят
```

## 3. Полный анализ SonarScanner

```bash
# токен: SonarQube -> My Account -> Security -> Generate Tokens
export SONAR_TOKEN=<ваш_токен>
./run-sonar.sh
```

Скрипт делает ровно то, что требует методичка, но без ручного ввода:

```bash
dotnet-sonarscanner begin /k:"MyApp" /d:sonar.host.url="http://localhost:9000" \
    /d:sonar.token="$SONAR_TOKEN" /d:sonar.cs.opencover.reportsPaths="**/coverage.opencover.xml"
dotnet build MyApp.sln
dotnet-sonarscanner end /d:sonar.token="$SONAR_TOKEN"
```

Отчёт о покрытии создаёт `coverlet.msbuild` при `dotnet test`
(файл `MyApp.Tests/coverage.opencover.xml`), сканер его подхватывает.

Если сканера ещё нет:

```bash
dotnet tool install --global dotnet-sonarscanner
```

## 4. Что смотреть в интерфейсе (для отчёта и скриншотов)

Откройте `http://localhost:9000/dashboard?id=MyApp`:

| Раздел | Что ожидать на этом проекте |
|---|---|
| **Bugs** | 0 — исключения обработаны, `NaN` и выход за абсолютный ноль валидируются |
| **Vulnerabilities** | 0 — нет работы с файлами/сетью/SQL, нет зашитых секретов |
| **Security Hotspots** | нет или единицы (например, `Random` не используется) |
| **Code Smells** | возможны рекомендации по `PasswordStrengthChecker` (много условий) и по дублированию проверки на пустой набор в `StatisticsService` |
| **Coverage** | ~90 % и выше после `dotnet test` с coverlet |
| **Duplications** | низкий процент; повторяющаяся проверка `values.Count == 0` — кандидат на вынос в отдельный метод |
| **Maintainability / Technical Debt** | рейтинг A, технический долг — минуты |

Полезно сделать два прогона — «до» и «после» — если будете править замечания:
первый скриншот сразу после `run-sonar.sh`, второй — после исправлений.

## 5. Выводы (шаблон, дополнить своими цифрами)

Анализ показал, что проект не содержит дефектов уровня Bug и уязвимостей:
все входные данные валидируются, внешние зависимости скрыты за интерфейсами
`ILogger` и `IOrderRepository`. Основные замечания SonarQube относятся к
сопровождаемости: повторяющиеся проверки аргументов в `StatisticsService`
(признак дублирования) и ветвление в `PasswordStrengthChecker`
(рекомендуется разбить на методы `HasDigit/HasUpper/HasLower`).
Покрытие тестами выше 90 % подтверждает, что основная логика проверена,
а технический долг измеряется минутами — проект сопровождаем.
