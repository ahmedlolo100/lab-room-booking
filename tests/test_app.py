import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_catalogue(client):
    response = client.get('/api/catalogue')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert data[0]['name'] == 'Lab 101'



    #نجرب التيست بايظ
    

def test_book_time_slot(client):
    booking_data = {
        "room_id": 1,
        "date": "2024-05-20",
        "start_time": "10:00",
        "end_time": "12:00"
    }
    response = client.post('/api/book', json=booking_data)
    assert response.status_code == 201
    assert response.get_json()['message'] == "Booking successful"



    #اختبار منع الحجز في نفس الوقت

def test_prevent_booking_overlap(client):
    b1 = {"room_id": 1, "date": "2024-05-21", "start_time": "10:00", "end_time": "12:00"}
    client.post('/api/book', json=b1)

    b2 = {"room_id": 1, "date": "2024-05-21", "start_time": "11:00", "end_time": "13:00"}
    response = client.post('/api/book', json=b2)
    
    assert response.status_code == 400
    assert "already booked" in response.get_json()['error']




    #اختبار الحد الاقصى ساعتين باليوم

def test_prevent_more_than_2_hours_per_day(client):
    b1 = {"room_id": 2, "date": "2024-05-22", "start_time": "09:00", "end_time": "10:00"}
    client.post('/api/book', json=b1)

    b2 = {"room_id": 3, "date": "2024-05-22", "start_time": "11:00", "end_time": "12:00"}
    client.post('/api/book', json=b2)

    b3 = {"room_id": 4, "date": "2024-05-22", "start_time": "13:00", "end_time": "14:00"}
    response = client.post('/api/book', json=b3)
    
    assert response.status_code == 400
    assert "exceed 2 hours" in response.get_json()['error']




    #تيست login


def test_user_login(client):
    # بنجرب نسجل دخول
    login_data = {
        "email": "student@test.com",
        "password": "password123",
        "role": "student"
     }
    response = client.post('/api/login', json=login_data)
    
    assert response.status_code == 200
    assert "token" in response.get_json()


def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200

def test_admin_block(client):
    response = client.post('/api/admin/block', json={"room_id": 1, "reason": "maintenance"})
    assert response.status_code == 200