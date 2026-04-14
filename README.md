# 🎨 ArtSpace - Картинная галерея

Современное веб-приложение для управления галереей картин с возможностью просмотра, добавления, редактирования и удаления произведений искусства.

![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688?logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![SQLite](https://img.shields.io/badge/SQLite-3-blue?logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Особенности

- 🖼️ **Просмотр галереи** - красивые карточки с картинами
- ➕ **Добавление картин** - загрузка изображений и метаданных
- ✏️ **Редактирование** - изменение информации о картинах
- 🗑️ **Удаление** - удаление картин из галереи
- 📊 **Статистика** - количество картин, художников, даты
- 🎨 **Современный дизайн** - темная тема, анимации, градиенты
- 📱 **Адаптивность** - работает на всех устройствах
- 🔌 **REST API** - полный API для интеграции

## 🛠️ Технологии

### Backend
- **FastAPI** - современный веб-фреймворк
- **SQLAlchemy** - ORM для работы с БД
- **SQLite** - легковесная база данных
- **Pillow** - генерация примеров изображений

### Frontend
- **HTML5/CSS3** - современная верстка
- **JavaScript** - интерактивность
- **Font Awesome** - иконки
- **Google Fonts** - шрифт Inter

## 📁 Структура проекта
online_gallery-galustov/  
│  
├── app/ # Основной модуль приложения  
│ ├── init.py # Инициализация пакета  
│ ├── main.py # Главный файл (маршруты и API)  
│ ├── models.py # Модели базы данных  
│ ├── database.py # Настройка подключения к БД  
│ └── utils.py # Вспомогательные функции  
│  
├── paintings/ # Папка с загруженными изображениями  
├── venv/ # Виртуальное окружение  
├── data.db # База данных SQLite  
├── requirements.txt # Зависимости проекта  
├── run.py # Точка входа для запуска  
└── README.md # Документация


## 🚀 Установка и запуск

### 1. Клонирование репозитория


git clone https://github.com/YOUR_USERNAME/eb_project.git
cd eb_project

### 2. Создание виртуального окружения
Windows:  
python -m venv venv  
venv\Scripts\activate  

Mac/Linux:  
python3 -m venv venv  
source venv/bin/activate  

### 3. Установка зависимостей  
pip install -r requirements.txt  

### 4. Запуск приложения  
python run.py  

### 5. Открыть в браузере  
text  
http://localhost:8000

