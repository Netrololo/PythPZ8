from sqlalchemy import create_engine
from sqlalchemy.orm import Session

class DBSettings():
    @staticmethod
    def get_session():
        engine = create_engine("postgresql+psycopg2://postgres:20021107@localhost:5432/testtest")
        return Session(bind=engine)
    