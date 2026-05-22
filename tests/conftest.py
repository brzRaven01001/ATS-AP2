import os
import sqlite3
import pytest

@pytest.fixture(autouse=True)
def setup_banco_dados(monkeypatch):
    test_db = 'test.db'
    monkeypatch.setenv('DATABASE_URL', test_db)
    
    conn = sqlite3.connect(test_db)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE produtos (id INTEGER, nome TEXT, estoque INTEGER)")
    cursor.execute("INSERT INTO produtos VALUES (1, 'Camiseta Geek', 10)")
    cursor.execute("INSERT INTO produtos VALUES (2, 'Caneca sem estoque', 0)")
    conn.commit()
    
    yield conn
    
    conn.close()
    if os.path.exists(test_db):
        os.remove(test_db)