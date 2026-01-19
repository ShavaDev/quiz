"""можно использовать разные запросы к функции session_db
к примеру создать данную функцию как контекстный менеджер и работать через with
а можно явно указать тип данных db: Session и приравнять к встроенной функции
FastAPI Depends(), она говорит о том что значение данной переменной будет строго
зависеть от выполнения данной функции
Depends работает ТОЛЬКО в функциях-обработчиках (эндпоинтах), которые вызываются самим FastAPI
Для сервисного слоя используем контекстный менеджер with session_db() as db:.
Это гарантирует изоляцию транзакции и автоматическое закрытие соединения
с БД без зависимости от внешних фреймворков (FastAPI)."""

from typing import Optional

from .models import Questions, Results, UserAnswer, Users
from database import session_db


# add user func
def create_user_db(pk: Optional[int], name: str, phone_number: str,
                   email: str, password: str, level: str = "easy"):
    with session_db() as db:
        try:
            new_user = Users(id=pk, name=name, phone_number=phone_number,
                             email=email, level=level, password=password)
            db.add(new_user)
            db.commit()
            db.refresh(
                new_user)  # обновить объект данными из БД, refresh нужен, чтобы подтянуть ID, созданный базой, в объект
            return {"status": True, "message": "Пользователь добавлен", "user_id": new_user.id}
        except Exception as e:
            # Здесь не обязательно делать rollback, так как он есть в session_db,
            # но можно обработать специфичные ошибки (например, дубликат email)
            return {"status": False, "message": f"Ошибка: {str(e)}"}


# get all users
def get_users_db():
    with session_db() as db:
        try:
            users = db.query(Users).all()
            return {"status": True, "users": users}
        except Exception as e:
            return {"status": False, "message": f"Ошибка: {str(e)}"}


# get exact user
def get_exact_user(pk: int):
    with session_db() as db:
        try:
            user = db.query(Users).filter_by(id=pk).first()
            return {"status": True, "user": user}
        except Exception as e:
            return {"status": False, "message": f"Ошибка: {str(e)}"}


# save user answer
def save_user_answer(pk: int, user_id: int, answer: str,
                     question_id: int):
    with session_db() as db:
        try:
            exact_question = db.query(Questions).filter_by(id=question_id).first()
            if exact_question:
                correctness = exact_question.correct_answer == answer
                if correctness:
                    results = db.query(Results).filter_by(user_id=user_id).first()
                    if results:
                        results.correct_answers += 1
                    else:
                        results = Results(user_id=user_id, question_id=question_id, correct_answers=1)
                        db.add(results)
                    db.commit()
                    db.refresh(results)

                    new_answer = UserAnswer(
                        id=pk,
                        user_id=user_id,
                        question_id=question_id,
                        correctness=correctness,
                    )
                db.add(new_answer)
                db.commit()
                db.refresh(new_answer)
                return {"status": True, "message": "Answer saved", "correct": correctness}
            return {"status": False, "message": "Вопрос не найден"}
        except Exception as e:
            return {"status": False, "message": f"Ошибка: {str(e)}"}


# get user result
def get_user_result_db(pk: int):
    with session_db() as db:
        try:
            user_result = db.query(Results).filter_by(user_id=pk).first()
            return {"status": True, "user_result": user_result}
        except Exception as e:
            return {"status": False, "message": f"Ошибка: {str(e)}"}
