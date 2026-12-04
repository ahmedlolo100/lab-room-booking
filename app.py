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

# القصة التانية: Book a Time Slot (KAN-5)
@app.route('/api/book', methods=['POST'])
def book_slot():
    data = request.get_json()
    
    # التحقق من وجود البيانات
    if not data or 'room_id' not in data:
        return jsonify({"error": "Missing data"}), 400
        
    # حفظ الحجز (في الحقيقي هنحفظه في database)
    new_booking = {
        "id": len(BOOKINGS) + 1,
        "room_id": data['room_id'],
        "date": data['date'],
        "start_time": data['start_time'],
        "end_time": data['end_time']
    }
    BOOKINGS.append(new_booking)
    
    return jsonify({"message": "Booking successful", "booking": new_booking}), 201