from fastapi import FastAPI, Form
from fastapi.responses import JSONResponse
from database import get_connection

app = FastAPI()

@app.get("/")
def home():
    return {"message": "VHNSNC API is running"}

@app.post("/login")
def login(roll: str = Form(...), dob: str = Form(...)):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT roll_no, name FROM students WHERE roll_no=%s AND dob=%s"
    cursor.execute(query, (roll, dob))
    user = cursor.fetchone()

    conn.close()

    if user:
        return {
            "status": "success",
            "roll_no": user["roll_no"],
            "name": user["name"]
        }
    else:
        return {
            "status": "failed",
            "message": "Invalid Roll No or DOB"
        }

@app.get("/student/{roll}")
def get_student(roll: str):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM students WHERE roll_no=%s"
    cursor.execute(query, (roll,))
    student = cursor.fetchone()

    conn.close()

    if student:
        return {
            "status": "success",
            "data": student
        }
    else:
        return {
            "status": "failed",
            "message": "Student not found"
        }
