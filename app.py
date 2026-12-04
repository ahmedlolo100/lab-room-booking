from flask import Flask, jsonify, request

app = Flask(__name__)

# بيانات وهمية (Test Data) عشان نعرض الكتالوج
ROOMS = [
    {"id": 1, "name": "Lab 101", "type": "room", "status": "available"},
    {"id": 2, "name": "Arduino Kit A", "type": "kit", "status": "available"}
]

# القصة الأولى: View Catalogue of Rooms and Kits (KAN-4)
@app.route('/api/catalogue', methods=['GET'])
def get_catalogue():
    return jsonify(ROOMS)

if __name__ == '__main__':
    app.run(debug=True)






    #اضافه api في الحجوزات


    

    # قائمة عشان نحفظ فيها الحجوزات (مؤقتاً)
BOOKINGS = []

 # القصة التانية والتالتة: Book a Time Slot + Prevent Overlap
@app.route('/api/book', methods=['POST'])
def book_slot():
    data = request.get_json()
    
    if not data or 'room_id' not in data:
        return jsonify({"error": "Missing data"}), 400
        
    room_id = data['room_id']
    date = data['date']
    start_time = data['start_time']
    end_time = data['end_time']

    # 1. التحقق من التداخل (Key Rule)
    for booking in BOOKINGS:
        if booking['room_id'] == room_id and booking['date'] == date:
            # لو الوقت الجديد بيتداخل مع حجز قديم
            if (start_time < booking['end_time']) and (end_time > booking['start_time']):
                return jsonify({"error": "This room is already booked at this time"}), 400

    # 2. لو مفيش تداخل، نحفظ الحجز
    new_booking = {
        "id": len(BOOKINGS) + 1,
        "room_id": room_id,
        "date": date,
        "start_time": start_time,
        "end_time": end_time
    }
    BOOKINGS.append(new_booking)
    
    return jsonify({"message": "Booking successful", "booking": new_booking}), 201

