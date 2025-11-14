# Django DRF Auth & RBAC Example

## Описание

Проект демонстрирует кастомную систему аутентификации и авторизации на Django REST Framework и PostgreSQL:
- Регистрация, логин (JWT), обновление профиля, мягкое удаление аккаунта
- Гибкая RBAC: роли, бизнес-объекты и правила доступа (полный контроль над CRUD)
- Без использования встроенных auth-функций "из коробки"
- Примеры mock-views для проверки доступа к ресурсам

## Основная архитектура

- **User** – кастомная модель пользователя с email/паролем и связью с ролями
- **Role** – роли типа admin, manager, user и прочие
- **BusinessElement** – бизнес-объекты, к которым назначаются права (например, 'products', 'orders')
- **AccessRoleRule** – правила доступа (чтение, создание, обновление, удаление, доступ только к своим объектам)

## Аутентификация

- Пароли хранятся через bcrypt (Django настроен на хеширование через `BCryptSHA256PasswordHasher`)
- Логин выдает JWT (HS256), который используется для идентификации в запросах
- Кастомный middleware или custom authentication class DRF извлекает пользователя из токена

## Запуск проекта

1. Клонируйте проект и перейдите в папку проекта
2. Установите зависимости:  
   `pip install -r requirements.txt`
3. Создайте базу в PostgreSQL и пропишите параметры в `settings.py`  
DATABASES = {
'default': {
'ENGINE': 'django.db.backends.postgresql',
'NAME': 'имя_базы',
'USER': 'пользователь',
'PASSWORD': 'пароль',
'HOST': 'localhost',
'PORT': '5432',
}
}
4. Выполните миграции  
`python manage.py migrate`
5. Загрузите тестовые данные (роли и правила)  
`python manage.py loaddata core/fixtures/roles.json core/fixtures/access_rules.json`
6. Запустите сервер  
`python manage.py runserver`
7. Используйте эндпоинты:
- `/api/register/` — регистрация
- `/api/login/` — логин (JWT выдаётся в ответе)
- `/api/products/` — пример mock-view c RBAC

## Пример HTTP-запроса (логин):

POST /api/login/
{
"email": "user@example.com",
"password": "pass1234"
}
Ответ:  
`{"token": "<ваш JWT>"}`

## Права доступа

- 401 Unauthorized — пользователь не аутентифицирован (нет токена)
- 403 Forbidden — недостаточно прав по правилам RBAC

## Как добавить роли/правила

- Через Django admin (`/admin/`)
- Через фикстуры (загрузка тестовых данных)
- Через кастомные админ-эндпоинты, если реализуете

## Тесты

Запуск тестов:
python manage.py test core
undefined