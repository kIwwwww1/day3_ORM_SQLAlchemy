from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine('postgresql://postgres:12345@localhost:5432/postgres', echo=False)

Session = sessionmaker(bind=engine)
session = Session()

Base = declarative_base()

class Students(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    age = Column(Integer)
    grade = Column(String(50))

Base.metadata.create_all(engine)

def create_students():
    student1 = Students(name='Danil', age=18, grade='Fifth')
    session.add(student1)
    session.commit()

    student2 = Students(name='Kirill', age=21, grade='Trird')
    student3 = Students(name='Anton', age=15, grade='Fifth')
    session.add_all([student2, student3])
    session.commit()

def get_all_students():
    students = session.query(Students)
    for student in students:
        print(student.name, student.age, student.grade)

def get_data_id_order():
    students = session.query(Students).order_by(Students.name)
    for student in students:
        print(student.name)

def get_data_by_filtering():
    student = session.query(Students).filter_by(name='Danil').first()
    print(student.name, student.age)

def count_students():
    students = session.query(Students).count()
    print(students)

def update_value():
    student = session.query(Students).filter_by(name='Kirill').first()
    student.name = 'Katya'
    print(student.name, student.age)
    session.commit()

def delete_data():
    student = session.query(Students).filter_by(name='Anton').first()
    session.delete(student)
    session.commit()
    