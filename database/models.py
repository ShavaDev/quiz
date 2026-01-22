"""
User
id
name
phone_number
level
reg_date

Question
id
qtext
v1
v2
v3
v4
level
correct_answer


UserAnswer
id
uid
answer
qid
correctness


Result
id
uid
correct_answers


"""
from database import Base
from sqlalchemy import String, Integer, Column, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime


class Users(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(length=256), nullable=False)
    phone_number = Column(String(length=32), nullable=True)
    email = Column(String(length=64), nullable=True, unique=True)
    password = Column(String(length=32), nullable=True)
    level = Column(String(length=32), nullable=False, default="easy")
    reg_date = Column(DateTime, default=datetime.now)

    answers = relationship("UserAnswer", back_populates="user_fk", passive_deletes=True)
    questions = relationship("Questions", back_populates="author", passive_deletes=True)
    results = relationship("Results", back_populates="user_fk", passive_deletes=True)

    def __str__(self):
        return self.name


class Questions(Base):
    __tablename__ = "questions"
    id = Column(Integer, primary_key=True, autoincrement=True)
    author_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    question_text = Column(String(length=256), nullable=False)
    v1 = Column(String(length=64), nullable=False)
    v2 = Column(String(length=64), nullable=False)
    v3 = Column(String(length=64), nullable=True)
    v4 = Column(String(length=64), nullable=True)
    level = Column(String(length=64), nullable=False, default="easy")
    correct_answer = Column(String(length=64), nullable=False)

    author = relationship("Users", back_populates="questions", lazy="selectin")
    answers = relationship("UserAnswer", back_populates="question_fk", passive_deletes=True)
    results = relationship("Results", back_populates="question_fk", passive_deletes=True)

    def __str__(self):
        return self.question_text


class UserAnswer(Base):
    __tablename__ = "user_answers"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    answer = Column(String(length=64), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id", ondelete="CASCADE"), nullable=False, index=True)
    correctness = Column(Boolean, nullable=False, default=False)

    user_fk = relationship("Users", lazy="selectin", back_populates="answers")
    question_fk = relationship("Questions", lazy="selectin", back_populates="answers")

    def __str__(self):
        return f"Ответы юзеров на вопрос {self.question_fk.question_text}"


class Results(Base):
    __tablename__ = "results"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    question_id = Column(Integer, ForeignKey("questions.id", ondelete="CASCADE"))
    correct_answers = Column(Integer, default=0)

    user_fk = relationship("Users", lazy="selectin", back_populates="results")
    question_fk = relationship("Questions", lazy="selectin", back_populates="results")

    def __str__(self):
        return f"Результаты юзеров на вопрос {self.question_fk.question_text}"
