from pydantic import BaseModel, Field, field_validator

# -------------------------------------------------------------------
# Задание 1.4
# -------------------------------------------------------------------
class UserId(BaseModel):
    name: str
    id: int

# -------------------------------------------------------------------
# Задание 1.5
# -------------------------------------------------------------------
class UserAge(BaseModel):
    name: str
    age: int

# -------------------------------------------------------------------
# Задание 2.1
# -------------------------------------------------------------------
class FeedbackSimple(BaseModel):
    name: str
    message: str

# -------------------------------------------------------------------
# Задание 2.2 (с валидацией)
# -------------------------------------------------------------------
class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator('message')
    @classmethod
    def check_forbidden_words(cls, v: str):
        forbidden = ['кринж', 'рофл', 'вайб']
        lower_v = v.lower()
        for word in forbidden:
            if word in lower_v:
                raise ValueError('Использование недопустимых слов')
        return v