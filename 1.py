from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class Course(BaseModel):
    id: int 
    code: str = Field(min_length=1)
    name: str = Field(min_length=1)
    duration: int = Field(gt=0)
    fee: float = Field(ge=0)

class UpdateCourse(BaseModel):
    code: str = Field(min_length=1)
    name: str = Field(min_length=1)
    duration: int = Field(gt=0)
    fee: float = Field(ge=0)

@app.post("/courses")
def new_course(course: Course):
     for c in courses:
        if c["code"] == course.code:
            raise HTTPException(status_code=400, detail="Code already exists")
     courses.append({
        "id": course.id,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
     })
     return {
        "message": "Created course successfully",
        "data": courses
     }

@app.get("/courses")
def get_courses(
        keyword: str | None = None,
        min_fee: float | None = None,
        max_fee: float | None = None
    ):
    result = []
    for course in courses:
        if keyword is not None:
            if keyword.lower() not in course["name"].lower() and keyword.lower() not in course["code"].lower():
                continue
        if min_fee is not None and course["fee"] < min_fee:
            continue
        if max_fee is not None and course["fee"] > max_fee:
            continue
        result.append(course)
    return result

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course
    raise HTTPException(status_code=404, detail="course not found")

@app.put("/courses/{course_id}")
def update_course(course_id: int, course: UpdateCourse):
    for c in courses:
        if c["id"] == course_id:
            c["code"] = course.code
            c["name"] = course.name
            c["duration"] = course.duration
            c["fee"] = course.fee
            return {
                "message": "Updated course successfully",
                "data": c
            }
    raise HTTPException(status_code=404, detail="course not found")

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)
            return {"message": "Deleted successfully"}
    raise HTTPException(status_code=404, detail="course not found")