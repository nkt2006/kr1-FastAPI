from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
from models import UserId, UserAge, FeedbackSimple, Feedback

app = FastAPI()

# Задание 1.1
@app.get("/")
async def root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# Задание 1.2
@app.get("/html")
async def get_html():
    return FileResponse("index.html")

# Задание 1.3
@app.post("/calculate")
async def calculate(num1: int = Query(...), num2: int = Query(...)):
    return {"result": num1 + num2}

# Задание 1.4
user = UserId(name="Иван Иванов", id=1)

@app.get("/users")
async def get_user():
    return user

# Задание 1.5
@app.post("/user")
async def create_user(user_data: UserAge):
    is_adult = user_data.age >= 18
    return {
        "name": user_data.name,
        "age": user_data.age,
        "is_adult": is_adult
    }

# Задание 2.1
feedbacks_simple = []

@app.post("/feedback_v1")
async def create_feedback_simple(feedback: FeedbackSimple):
    feedbacks_simple.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}

# Задание 2.2
feedbacks = []

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}