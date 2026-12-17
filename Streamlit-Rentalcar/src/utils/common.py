### Dependencies ###
import streamlit as slt 
import pandas as pd 
import os 
from sqlalchemy import create_engine, text
from datetime import datetime 


### DATA VARIABLES ###
POSTGRES_DATABASE = RENTAL_CAR_DB = os.environ["RENTAL_CAR_DB"]
TABLE = "rental"
ID = "rental_id"

### APP ###
engine = create_engine(POSTGRES_DATABASE, echo=True)

def load_db():
    """
    Load complete rental dataset from database, newest first
    """
    try:
        with engine.connect() as conn:
            return pd.read_sql(
                f"SELECT * FROM {TABLE} ORDER BY {ID} DESC",
                conn,
                index_col= ID
            )
    except Exception as e :
        print(f"DB load error: {e}")
        return pd.DataFrame()
    
def write_on_db(estimation):
    """
    Write prediction to database with managed ID
    """
    try:
        with engine.connect() as conn:
            result = conn.execute(text(f"SELECT COALESCE(MAX({ID}), 0) FROM {TABLE}")) 
            estimation["rental_id"] = result.scalar() + 1
            estimation["created_at"] = int(datetime.now().timestamp()* 1000)
            
            estimation.to_sql(name=TABLE, con=engine, index=False, if_exists="append")
    except Exception as e:
        print(f"DB error: {e}")
        raise 