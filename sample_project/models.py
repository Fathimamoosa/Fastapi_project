from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from database import Base

class Expense(Base):
    __tablename__ ="expense"
    expense_id =Column(Integer,primary_key=True,index=True)
    name=Column(String(200),nullable=False)
    amount=Column(Float,nullable=False)
    category=Column(String(200),nullable=False)
    expense_date=Column(DateTime,nullable=False, server_default=func.now())


class Salary(Base):
    __tablename__="salary"
    salary_id=Column(Integer,primary_key=True,index=True)
    salary_amount=Column(Float)