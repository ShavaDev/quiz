from fastapi import APIRouter
from database.test_service import *

test_router = APIRouter(prefix="/test", tags=["Test API"])


@test_router.post("/add_question_to_db")
async def add_question_api(pk: int, question_text: str, v1: str, v2: str,
                           correct_answer: str, v3: str = None, v4: str = None, level: str = "easy"):
    result = add_question_db(pk=pk, question_text=question_text,
                             v1=v1, v2=v2, v3=v3, v4=v4,
                             correct_answer=correct_answer, level=level)
    return {"status": True, "message": result}


@test_router.get("/get_20_questions")
async def get_20_questions():
    result = get_20_question_db()
    return {"status": True, "message": result}


@test_router.get("/get_top_10_users")
async def get_user_result():
    result = get_top_10_users_db()
    return {"status": True, "message": result}
