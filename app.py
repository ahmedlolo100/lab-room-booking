
from flask import Flask, jsonify, request, render_template
from datetime import datetime

app = Flask(__name__)

# 1. البيانات الأساسية
ROOMS = [
    {"id": 1, "name": "Lab 101", "type": "room", "status": "available"},
    {"id": 2, "name": "Lab 102", "type": "room", "status": "available"},
    {"id": 3, "name": "Lab 103", "type": "room", "status": "available"},
    {"id": 4, "name": "Arduino Kit A", "type": "kit", "status": "available"},
    {"id": 5, "name": "Arduino Kit B", "type": "kit", "status": "available"},
    {"id": 6, "name": "Raspberry Pi Kit", "type": "kit", "status": "available"}
]

BOOKINGS = []

# 2. الصفحات (Pages)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/my-bookings')
def my_bookings():
    return render_template('my_bookings.html')

# 3. الـ APIs
@app.route('/api/catalogue', methods=['GET'])
def get_catalogue():
    return jsonify(ROOMS)

@app.route('/api/book', methods=['POST'])
def book_slot():
    data = request.get_json()
    
    if not data or 'room_id' not in data:
        return jsonify({"error": "Missing data"}), 400
        
    room_id = data['room_id']
    date = data['date']
    start_time = data['start_time']
    end_time = data['end_time']




   # KAN-15: Prevent past date and time bookings
    from datetime import datetime
    now = datetime.now()
    # بنجمع التاريخ والوقت اللي المستخدم اختارهم عشان نقارنهم بالوقت الحالي
    try:
        booking_datetime = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
    except ValueError:
        return jsonify({"error": "Invalid date or time format"}), 400

    if booking_datetime < now:
        return jsonify({"error": "You cannot book a time in the past! Please select a future time."}), 400


    

    # التأكد من عدم وجود تداخل
    for booking in BOOKINGS:
        if booking['room_id'] == room_id and booking['date'] == date:
            if (start_time < booking['end_time']) and (end_time > booking['start_time']):
                return jsonify({"error": "This room is already booked at this time"}), 400

    # حساب الساعات
    total_hours_today = 0
    for b in BOOKINGS:
        if b['date'] == date:
            format_str = "%H:%M"
            t1 = datetime.strptime(b['start_time'], format_str)
            t2 = datetime.strptime(b['end_time'], format_str)
            total_hours_today += (t2 - t1).seconds / 3600

    format_str = "%H:%M"
    t1_new = datetime.strptime(start_time, format_str)
    t2_new = datetime.strptime(end_time, format_str)
    new_hours = (t2_new - t1_new).seconds / 3600

    if total_hours_today + new_hours > 2.0:
        return jsonify({"error": "Cannot exceed 2 hours of booking per day"}), 400

    # الحفظ
    new_booking = {
        "id": len(BOOKINGS) + 1,
        "room_id": room_id,
        "date": date,
        "start_time": start_time,
        "end_time": end_time
    }
    BOOKINGS.append(new_booking)
    
    return jsonify({"message": "Booking successful", "booking": new_booking}), 201

@app.route('/api/bookings', methods=['GET'])
def get_bookings():
    return jsonify(BOOKINGS), 200

@app.route('/api/cancel/<int:booking_id>', methods=['DELETE'])
def cancel_booking(booking_id):
    global BOOKINGS
    BOOKINGS = [b for b in BOOKINGS if b['id'] != booking_id]
    return jsonify({"message": "Booking cancelled successfully"}), 200

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or 'email' not in data or 'password' not in data:
        return jsonify({"error": "Missing email or password"}), 400
        
    return jsonify({
        "message": "Login successful",
        "token": "fake-jwt-token-12345",
        "role": data.get('role', 'student')
    }), 200

# 4. تشغيل السيرفر
if __name__ == '__main__':
    app.run(debug=True)