#!/usr/bin/env bash
# Полный цикл анализа MyApp в SonarQube (лабораторная работа №7, вариант 2).
#
# Предварительно:
#   1) поднять SonarQube:       docker compose up -d
#   2) дождаться http://localhost:9000 и войти (admin / admin)
#   3) My Account -> Security -> сгенерировать токен
#   4) экспортировать токен:    export SONAR_TOKEN=<токен>
#
# Запуск:                       ./run-sonar.sh
set -euo pipefail

: "${SONAR_TOKEN:?Не задан SONAR_TOKEN. Получите токен в SonarQube: My Account -> Security}"

SONAR_HOST="${SONAR_HOST:-http://localhost:9000}"
PROJECT_KEY="${PROJECT_KEY:-MyApp}"
# Версию сканера можно зафиксировать: export SCANNER_VERSION=10.2.1.1211
SCANNER_VERSION="${SCANNER_VERSION:-}"

# --- 1. Установка SonarScanner for .NET, если его нет ---
export PATH="$PATH:$HOME/.dotnet/tools"
if ! command -v dotnet-sonarscanner >/dev/null 2>&1; then
  if [ -n "${SCANNER_VERSION}" ]; then
    echo ">>> Устанавливаю dotnet-sonarscanner ${SCANNER_VERSION}"
    dotnet tool install --global dotnet-sonarscanner --version "${SCANNER_VERSION}"
  else
    echo ">>> Устанавливаю последнюю версию dotnet-sonarscanner"
    dotnet tool install --global dotnet-sonarscanner
  fi
fi

# --- 2. Тесты с покрытием (coverlet -> OpenCover) ---
echo ">>> Прогон тестов с покрытием"
dotnet test MyApp.sln \
  /p:CollectCoverage=true \
  /p:CoverletOutputFormat=opencover \
  /p:CoverletOutput=./coverage.opencover.xml \
  --verbosity minimal

# --- 3. Начало анализа ---
echo ">>> sonarscanner begin"
dotnet-sonarscanner begin \
  /k:"${PROJECT_KEY}" \
  /n:"MyApp" \
  /v:"1.0" \
  /d:sonar.host.url="${SONAR_HOST}" \
  /d:sonar.token="${SONAR_TOKEN}" \
  /d:sonar.cs.opencover.reportsPaths="**/coverage.opencover.xml" \
  /d:sonar.exclusions="**/bin/**,**/obj/**"

# --- 4. Сборка решения под наблюдением сканера ---
echo ">>> dotnet build"
dotnet build MyApp.sln --no-incremental

# --- 5. Завершение анализа и отправка результатов ---
echo ">>> sonarscanner end"
dotnet-sonarscanner end /d:sonar.token="${SONAR_TOKEN}"

echo
echo "Готово. Откройте ${SONAR_HOST}/dashboard?id=${PROJECT_KEY}"
