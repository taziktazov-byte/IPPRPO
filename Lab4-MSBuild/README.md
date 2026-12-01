# Лабораторная работа №4 — MSBuild (вариант 2)

**Задание (вариант 2):** добавить в `.csproj` условие, чтобы при конфигурации `Debug`
выводилось одно сообщение, а при `Release` — другое.

## Что сделано

Проект `MSBuildExample` (консольное приложение, .NET 8) с изменённым файлом
`MSBuildExample.csproj`:

1. Свойство `BuildMessage` определяется трижды с условиями:
   ```xml
   <BuildMessage Condition="'$(Configuration)' == 'Debug'">...</BuildMessage>
   <BuildMessage Condition="'$(Configuration)' == 'Release'">...</BuildMessage>
   <BuildMessage Condition="'$(BuildMessage)' == ''">...</BuildMessage>
   ```
   Последняя строка — «страховка» на случай нестандартной конфигурации.
2. Пользовательский таргет `ShowConfigurationMessage` цепляется к этапу компиляции
   (`BeforeTargets="CoreCompile"`) и печатает `$(BuildMessage)` с `Importance="high"`,
   поэтому сообщение видно и в окне Output Visual Studio, и в консоли MSBuild.
3. Дополнительно в Debug и Release задаются разные `DefineConstants`
   (`DEBUG_BUILD` / `RELEASE_BUILD`), а в Release включены `Optimize` и
   `TreatWarningsAsErrors` — сама сборка тоже становится разной.

## Запуск

```bash
cd Lab4-MSBuild/MSBuildExample

# Debug
dotnet build -c Debug        # либо: MSBuild MSBuildExample.csproj /p:Configuration=Debug

# Release
dotnet build -c Release      # либо: MSBuild MSBuildExample.csproj /p:Configuration=Release
```

Ожидаемый вывод в логе сборки:

```
ShowConfigurationMessage:
  Сборка в режиме Debug: включена отладочная информация, оптимизации отключены.
```

для `-c Debug` и

```
ShowConfigurationMessage:
  Сборка в режиме Release: код оптимизирован, отладочная информация отключена.
```

для `-c Release`.

Запуск собранного приложения:

```bash
dotnet run -c Debug     # Конфигурация: Debug
dotnet run -c Release   # Конфигурация: Release
```
