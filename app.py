from flask import Flask, jsonify, request

app = Flask(__name__)


# Exercise 1 & 2: Employee Service
@app.route('/employee')
def employee():
    data = {
        "id": 1,
        "name": "John",
        "department": "CSE",
        "salary": 50000
    }
    return jsonify(data)


@app.route('/employees')
def employees():
    data = [
        {
            "id": 1,
            "name": "John",
            "department": "CSE",
            "salary": 50000
        },
        {
            "id": 2,
            "name": "Priya",
            "department": "AI",
            "salary": 55000
        },
        {
            "id": 3,
            "name": "Rahul",
            "department": "ECE",
            "salary": 48000
        }
    ]
    return jsonify(data)


# Exercise 3: Product Service
@app.route('/product')
def product():
    product_id = request.args.get('id', default=1, type=int)

    products = {
        1: {
            "id": 1,
            "name": "Laptop",
            "price": 65000,
            "stock": 25
        },
        2: {
            "id": 2,
            "name": "Mouse",
            "price": 800,
            "stock": 50
        },
        3: {
            "id": 3,
            "name": "Keyboard",
            "price": 1500,
            "stock": 30
        }
    }

    product_data = products.get(product_id)

    if product_data:
        return jsonify(product_data)

    return jsonify({"error": "Product not found"}), 404


# Exercise 4: Weather Service
@app.route('/weather')
def weather():
    data = {
        "city": "Pune",
        "temperature": "28°C",
        "condition": "Cloudy"
    }
    return jsonify(data)


# Exercise 5: Result Service
@app.route('/result')
def result():
    roll = request.args.get('roll', default="101")

    students = {
        "101": {
            "roll": "101",
            "name": "John",
            "marks": 85,
            "grade": "A"
        },
        "102": {
            "roll": "102",
            "name": "Priya",
            "marks": 92,
            "grade": "A+"
        },
        "103": {
            "roll": "103",
            "name": "Rahul",
            "marks": 76,
            "grade": "B+"
        }
    }

    student = students.get(roll)

    if student:
        return jsonify(student)

    return jsonify({"error": "Student not found"}), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)