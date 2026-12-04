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











#نجرب test بايظ


def test_book_time_slot(client):
    # بنجرب نحجز قاعة (Lab 101) في وقت معين
    booking_data = {
        "room_id": 1,
        "date": "2024-05-20",
        "start_time": "10:00",
        "end_time": "12:00"
    }
    response = client.post('/api/book', json=booking_data)
    
    # المفروض الحجز ينجح (201 Created)
    assert response.status_code == 201
    assert response.get_json()['message'] == "Booking successful"


#.......................................................................................
#اختبار key rule منع الحجز في نفس الوقت




def test_prevent_booking_overlap(client):
    # 1. بنحجز قاعة
    booking_data = {
        "room_id": 1,
        "date": "2024-05-21",
        "start_time": "10:00",
        "end_time": "12:00"
    }
    client.post('/api/book', json=booking_data) # الحجز الأول (هينجح)

    # 2. بنحاول نحجز نفس القاعة في نفس الوقت
    overlap_data = {
        "room_id": 1,
        "date": "2024-05-21",
        "start_time": "11:00", # متداخل مع اللي فات
        "end_time": "13:00"
    }
    response = client.post('/api/book', json=overlap_data)
    
    # 3. المفروض النظام يرفض الحجز التاني (400 Bad Request)
    assert response.status_code == 400
    assert "already booked" in response.get_json()['error']