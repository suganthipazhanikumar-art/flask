
from flask import Flask,request, jsonify

app = Flask(__name__)
@app.route('/update', methods=['PUT'])
def update_student():
    data = request.json
    return jsonify({"message": "Student Updated", "data": data})




if __name__ == '__main__':
    app.run(debug=True)