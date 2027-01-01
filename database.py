import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text 

load_dotenv()

engine = create_engine(
    f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}",
    connect_args={
        "ssl": {
            "ca": "certs/isrgrootx1.pem"
        }
    }
)

def load_jobs_from_db():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT * FROM jobs"))
        result_all = result.all()
        jobs = [dict(row._mapping) for row in result_all]
        return jobs

def load_jobs_from_db(id):
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT * FROM jobs WHERE id= :val"), 
            val=id
        )
        rows = result.all()
        if len(rows) == 0:
            return None 
        else:
            return dict(rows[0])
