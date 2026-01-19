from sqlalchemy import create_engine  # Импортируем функцию, которая создаёт Engine (точку подключения к БД + управление соединениями)
from sqlalchemy.orm import sessionmaker, declarative_base  # Импортируем фабрику Session (sessionmaker) и базовый класс для ORM-моделей (declarative_base)
from contextlib import contextmanager

# Строка подключения: используем SQLite; база — файл quiz.db в текущей папке
DATABASE_URL = "sqlite:///quiz.db"

# Создаём Engine: через него SQLAlchemy будет подключаться к БД и выполнять SQL
engine = create_engine(DATABASE_URL,
                       echo=True,  # echo=True включает вывод всех SQL-запросов в консоль (удобно для обучения/отладки)
                       pool_size=10,  # сколько "постоянных" соединений держать в пуле
                       max_overflow=20,  # сколько временных соединений можно создать сверх pool_size
                       pool_timeout=30,  # сколько секунд ждать свободное соединение, если пул занят
                       pool_recycle=1800,  # переоткрывать соединения раз в N секунд (полезно против "обрывов")
                       pool_pre_ping=True,  # проверять соединение перед использованием (лечит "мертвые" коннекты)
                       )

# Создаём фабрику (конструктор) сессий: SessionLocal НЕ сессия, а "завод" сессий
SessionLocal = sessionmaker(bind=engine)  # bind=engine привязывает будущие Session к этому engine (то есть к этой базе)

# Создаём базовый класс ORM: от него будут наследоваться твои модели (таблицы)
# Внутри Base есть Base.metadata — описание схемы (таблицы/колонки) в памяти
Base = declarative_base()


# Dependency-функция для FastAPI: выдаёт Session на 1 запрос и гарантирует закрытие
# будет контекст менеджером
@contextmanager
def session_db():
    db = SessionLocal()  # Создаём конкретный объект Session (сессию) из фабрики SessionLocal
    # Это "рабочий контекст" для запросов + транзакций + отслеживания ORM-объектов
    try:
        yield db  # Отдаём Session наружу (в endpoint через Depends); после ответа выполнение вернётся сюда
    except Exception as e:
        db.rollback()  # Если в ходе запроса случилась ошибка — откатываем транзакцию (чтобы не осталось "грязного" состояния)
        raise e  # Пробрасываем исключение дальше, чтобы FastAPI вернул корректную ошибку
    finally:
        db.close()  # Закрываем Session в любом случае (возвращаем соединение в пул/освобождаем ресурсы)
