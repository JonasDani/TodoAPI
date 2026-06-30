from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = [
    {"id": 1, "task": "Belajar Flask", "status": "Belum Selesai"},
    {"id": 2, "task": "Mengerjakan Tugas CI/CD", "status": "Selesai"}
]

@app.route('/')
def home():
    return "Todo API Berhasil Berjalan!"

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json()

    new_task = {
        "id": len(tasks) + 1,
        "task": data["task"],
        "status": data["status"]
    }

    tasks.append(new_task)

    return jsonify(new_task), 201

if __name__ == '__main__':
    app.run(debug=True)