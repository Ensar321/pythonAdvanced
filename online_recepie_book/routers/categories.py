from fastapi import FastAPI,HTTPException
import sqlite3
from typing import List
from streamlit import status
from ..models.category import Category, CategoryCreate

router=FastAPI

@router.get('/categoriese/',response_model=Category)
def read_categories():
    conn:get_db_conn()
    cursor = conn.cursor()
    cursor.execute('''select * from recipes''')
    categories = cursor.fetchall()
    
