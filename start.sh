#!/bin/bash
cd "$(dirname "$0")"

export PORT=8080
unset PIP_USER

if command -v python3 &>/dev/null; then
    PYTHON_EXE=$(command -v python3)
elif command -v python &>/dev/null; then
    PYTHON_EXE=$(command -v python)
else
    echo "ОШИБКА: Python не найден в системе!"
    exit 1
fi

echo "Используется интерпретатор: $PYTHON_EXE"

# Попытка создать venv (если это разрешено окружением)
if [ ! -d "venv" ]; then
    echo "Создание виртуального окружения..."
    $PYTHON_EXE -m venv venv --system-site-packages || echo "Предупреждение: Не удалось создать venv, пробуем без него."
fi

# Активация, если venv существует
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
fi

# Установка зависимостей через найденный Python
if [ -f "requirements.txt" ]; then
    echo "Проверка зависимостей..."
    $PYTHON_EXE -m pip install --upgrade pip
    $PYTHON_EXE -m pip install -r requirements.txt || echo "Pip не смог установить пакеты, продолжаем..."
fi

echo "Запуск приложения..."
$PYTHON_EXE main.py