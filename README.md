# Blog

Учебный проект по дисциплине «Технологии создания интернет-приложений».

Проект представляет собой веб-приложение блога, разработанное с использованием фреймворка Django.

## Используемые технологии

- Python
- Django
- SQLite
- HTML
- CSS

## Установка и запуск

Для запуска проекта необходимо иметь установленные Python и Git.

### 1. Клонировать репозиторий

```bash
git clone https://github.com/dzhama1ka/blog.git
cd blog
```

### 2. Создать виртуальное окружение

```bash
python -m venv .venv
```

### 3. Активировать виртуальное окружение

Windows (CMD):

```cmd
.venv\Scripts\activate.bat
```

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 4. Установить зависимости

```bash
python -m pip install -r requirements.txt
```

### 5. Выполнить миграции базы данных

```bash
python manage.py migrate
```

### 6. Запустить сервер

```bash
python manage.py runserver
```

После запуска открыть в браузере:

http://127.0.0.1:8000/

Для остановки сервера нажать `Ctrl+C`.