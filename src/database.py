from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker,declarative_base

import os
database_url='postgresql://postgres:1234@localhost:5432/db'

# db=("DATABASE_URL",database_url)

engine=create_engine(database_url,
                     pool_size=10,
                     max_overflow=10,
                     pool_timeout=30)

sessionlocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()

def get_db():
    db=sessionlocal()  # to interact with db for each request
    try:
            yield db
    finally:
            db.close()
    