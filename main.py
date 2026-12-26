from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import mysql.connector
app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
def get_db():
    return mysql.connector.connect(host="localhost", user="root", password="Root@2026", database="career_bridge")
class User(BaseModel):
    name: str = ""; email: str; password: str; extra: str = ""
class Post(BaseModel):
    student_name: str; title: str; description: str; skill: str
class Job(BaseModel):
    company: str; title: str; description: str; salary: str
@app.post("/register/student")
def reg_student(u: User):
    db=get_db(); cur=db.cursor()
    cur.execute("INSERT INTO students (name,email,password,skill) VALUES (%s,%s,%s,%s)",(u.name,u.email,u.password,u.extra))
    db.commit(); db.close(); return {"msg":"Registered"}
@app.post("/login/student")
def login_student(u: User):
    db=get_db(); cur=db.cursor(dictionary=True)
    cur.execute("SELECT * FROM students WHERE email=%s AND password=%s",(u.email,u.password))
    r=cur.fetchone(); db.close(); return {"ok": bool(r), "user": r}
@app.post("/register/recruiter")
def reg_rec(u: User):
    db=get_db(); cur=db.cursor()
    cur.execute("INSERT INTO recruiters (name,company,email,password) VALUES (%s,%s,%s,%s)",(u.name,u.extra,u.email,u.password))
    db.commit(); db.close(); return {"msg":"Registered"}
@app.post("/login/recruiter")
def login_rec(u: User):
    db=get_db(); cur=db.cursor(dictionary=True)
    cur.execute("SELECT * FROM recruiters WHERE email=%s AND password=%s",(u.email,u.password))
    r=cur.fetchone(); db.close(); return {"ok": bool(r), "user": r}
@app.post("/login/admin")
def login_admin(u: User):
    return {"ok": u.email=="admin@gmail.com" and u.password=="admin123"}
@app.get("/posts")
def get_posts():
    db=get_db(); cur=db.cursor(dictionary=True); cur.execute("SELECT * FROM posts"); d=cur.fetchall(); db.close(); return d
@app.post("/posts")
def add_post(p: Post):
    db=get_db(); cur=db.cursor(); cur.execute("INSERT INTO posts (student_name,title,description,skill) VALUES (%s,%s,%s,%s)",(p.student_name,p.title,p.description,p.skill)); db.commit(); db.close(); return {"msg":"Added"}
@app.put("/posts/{id}")
def upd_post(id:int,p:Post):
    db=get_db(); cur=db.cursor(); cur.execute("UPDATE posts SET student_name=%s,title=%s,description=%s,skill=%s WHERE id=%s",(p.student_name,p.title,p.description,p.skill,id)); db.commit(); db.close(); return {"msg":"Updated"}
@app.delete("/posts/{id}")
def del_post(id:int):
    db=get_db(); cur=db.cursor(); cur.execute("DELETE FROM posts WHERE id=%s",(id,)); db.commit(); db.close(); return {"msg":"Deleted"}
@app.get("/jobs")
def get_jobs():
    db=get_db(); cur=db.cursor(dictionary=True); cur.execute("SELECT * FROM jobs"); d=cur.fetchall(); db.close(); return d
@app.post("/jobs")
def add_job(j:Job):
    db=get_db(); cur=db.cursor(); cur.execute("INSERT INTO jobs (company,title,description,salary) VALUES (%s,%s,%s,%s)",(j.company,j.title,j.description,j.salary)); db.commit(); db.close(); return {"msg":"Added"}
@app.put("/jobs/{id}")
def upd_job(id:int,j:Job):
    db=get_db(); cur=db.cursor(); cur.execute("UPDATE jobs SET company=%s,title=%s,description=%s,salary=%s WHERE id=%s",(j.company,j.title,j.description,j.salary,id)); db.commit(); db.close(); return {"msg":"Updated"}
@app.delete("/jobs/{id}")
def del_job(id:int):
    db=get_db(); cur=db.cursor(); cur.execute("DELETE FROM jobs WHERE id=%s",(id,)); db.commit(); db.close(); return {"msg":"Deleted"}
