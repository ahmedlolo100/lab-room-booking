from flask import Flask, jsonify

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