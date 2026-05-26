import os
import sys

# Указываем настройки проекта
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'DjangoWebProject1.settings')

# Добавляем путь к проекту
sys.path.insert(0, os.path.dirname(__file__))

# Импортируем Django
import django
django.setup()

from django.contrib.auth.models import User

# Создаем суперпользователя
username = 'admin'
email = 'admin@example.com'
password = 'admin123'

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username, email, password)
    print('=' * 50)
    print('✅ Суперпользователь успешно создан!')
    print('=' * 50)
    print(f'Логин: {username}')
    print(f'Пароль: {password}')
    print(f'Email: {email}')
    print('=' * 50)
else:
    print(f'⚠️ Пользователь {username} уже существует')