from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
db_url = "postgresql://postgres:1995@localhost:5432/application"
engine = create_engine(db_url)
Session = sessionmaker(autocommit=False,autoflush=False, bind=engine)