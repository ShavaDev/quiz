from fastapi import APIRouter
from database.user_service import *

user_router = APIRouter(prefix="/users", tags=["Users API"])


@user_router.post("/create_user")
async def create_user_api(pk: int, name: str, phone_number: str,
                          email: str, password: str, level: str = "easy"):
    result = create_user_db(pk=pk, name=name, phone_number=phone_number,
                            email=email, password=password, level=level)
    return {"status": True, "message": result}


@user_router.get("/get_all_users")
async def get_all_or_exact_user_api():
    result = get_users_db()
    return {"status": True, "message": result}


@user_router.get("/get_user_by_id")
async def get_exact_user_api(pk: int):
    result = get_exact_user(pk=pk)
    return {"status": True, "message": result}


@user_router.put("/save_user_answer")
async def save_user_api(pk: int, user_id: int, answer: str,
                        question_id: int):
    result = save_user_answer(pk=pk, user_id=user_id, answer=answer, question_id=question_id)
    return {"status": True, "message": result}


@user_router.get("/get_user_result")
async def get_user_result_api(pk: int):
    result = get_user_result_db(pk=pk)
    return {"status": True, "message": result}
