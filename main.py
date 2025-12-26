from database import init_db
from documentation.updater import update_knowledge

if __name__ == "__main__":
    init_db.init_db()
    update_knowledge(limit_pages=300)
    print("Система успешно запущена")
