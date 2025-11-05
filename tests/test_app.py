import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../app'))

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_page(client):
    response = client.get('/')
    assert response.status_code == 200

def test_save_document(client):
    response = client.post('/api/save', 
                         json={'filename': 'test.txt', 'content': 'test content'})
    assert response.status_code == 200
    assert b'status' in response.data

def test_syntax_check(client):
    response = client.post('/api/check-syntax', 
                         json={'code': 'print("hello")', 'language': 'python'})
    assert response.status_code == 200
