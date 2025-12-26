## ⚙️ Переменные окружения (.env)

Проект использует файл `.env` для хранения конфиденциальных данных  
(токены, ключи API, доступ к базе данных).

❗ Файл `.env` **не должен добавляться в репозиторий** и находится в `.gitignore`.

---

### 📌 Список переменных

| Переменная | Описание | Пример |
|-----------|----------|--------|
| `BOT_TOKEN` | Токен Telegram-бота (получается через BotFather) | `123456789:ABCdefGhIjKlmNoPQRstuVWxyz` |
| `YANDEX_API_KEY` | API-ключ Yandex Cloud | `AQVNxxxxxxxxxxxxxxxxxxxx` |
| `YANDEX_FOLDER_ID` | ID каталога в Yandex Cloud | `b1gdnupqulc7qfgjbo53` |
| `DB_HOST` | Хост базы данных PostgreSQL | `localhost` |
| `DB_PORT` | Порт базы данных PostgreSQL | `5432` |
| `DB_NAME` | Название базы данных | `mlada` |
| `DB_USER` | Пользователь базы данных | `postgres` |
| `DB_PASSWORD` | Пароль пользователя БД | `password` |

---

### 🧪 Пример файла `.env`

```env
BOT_TOKEN=123456789:ABCdefGhIjKlmNoPQRstuVWxyz

YANDEX_API_KEY=AQVNxxxxxxxxxxxxxxxxxxxx
YANDEX_FOLDER_ID=b1gdnupqulc7qfgjbo53

DB_HOST=localhost
DB_PORT=5432
DB_NAME=mlada
DB_USER=postgres
DB_PASSWORD=12345
