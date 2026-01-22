from .models import Questions, Results
from database import session_db
from sqlalchemy import desc


def add_question_db(pk: int, question_text: str, v1: str, v2: str,
                    correct_answer: str, v3: str = None, v4: str = None, level: str = "easy"):
    with session_db() as db:
        try:
            new_question = Questions(id=pk, question_text=question_text,
                                     v1=v1, v2=v2, v3=v3, v4=v4,
                                     correct_answer=correct_answer,
                                     level=level)
            db.add(new_question)
            db.commit()
            db.refresh(new_question)
            return {"status": True, "message": "Вопрос добавлен"}
        except Exception as e:
            return {"status": False, "message": str(e)}


def get_20_question_db():
    with session_db() as db:
        try:
            all_questions = db.query(Questions).all()
            return all_questions[:20]
        except Exception as e:
            return {"status": False, "message": str(e)}


def get_top_10_users_db():
    with session_db() as db:
        try:
            result = db.query(Results).order_by(desc(Results.correct_answers)).all()
            return result[:10]
        except Exception as e:
            return {"status": False, "message": str(e)}
