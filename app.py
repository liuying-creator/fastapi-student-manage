from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="学生管理系统")

students = []
next_id = 1

class StudentAdd(BaseModel):
    name: str
    age: int
    major: str

class StudentUpdate(BaseModel):
    name: str
    age: int
    major: str

@app.post("/student/add")
def add_student(stu: StudentAdd):
    global next_id
    name = stu.name.strip()
    if not name:
        raise HTTPException(status_code=400, detail="姓名不能为空")
    if stu.age <= 0 or stu.age > 100:
        raise HTTPException(status_code=400, detail="年龄范围不合理")
    for s in students:
        if s["name"] == name:
            raise HTTPException(status_code=400, detail="该学生已存在")
    new_stu = {
        "id": next_id,
        "name": name,
        "age": stu.age,
        "major": stu.major.strip()
    }
    students.append(new_stu)
    next_id += 1
    return {"code": 200, "msg": "新增成功", "data": new_stu}

@app.get("/student/{sid}")
def get_student(sid: int):
    for s in students:
        if s["id"] == sid:
            return {"code": 200, "data": s}
    raise HTTPException(status_code=404, detail="学生不存在")

@app.get("/student/list")
def list_all():
    return {"code": 200, "data": students}

@app.put("/student/{sid}")
def update_student(sid: int, stu: StudentUpdate):
    name = stu.name.strip()
    if not name:
        raise HTTPException(status_code=400, detail="姓名不能为空")
    if stu.age <= 0 or stu.age > 100:
        raise HTTPException(status_code=400, detail="年龄范围不合理")
    for s in students:
        if s["id"] == sid:
            s["name"] = name
            s["age"] = stu.age
            s["major"] = stu.major.strip()
            return {"code": 200, "msg": "修改成功", "data": s}
    raise HTTPException(status_code=404, detail="学生不存在")

@app.delete("/student/{sid}")
def del_student(sid: int):
    global students
    for i, s in enumerate(students):
        if s["id"] == sid:
            students.pop(i)
            return {"code": 200, "msg": "删除成功"}
    raise HTTPException(status_code=404, detail="学生不存在")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000)
