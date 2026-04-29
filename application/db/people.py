import sqlalchemy as sq
from sqlalchemy.orm import sessionmaker, declarative_base, relationship

DB = 'postgresql://postgres:postgres@localhost:5432/accounting'
engine = sq.create_engine(DB)

Base = declarative_base()

class Employees(Base):
    __tablename__ = "employees"

    id = sq.Column(sq.Integer, primary_key=True)
    full_name = sq.Column(sq.VARCHAR(200), nullable=False)

class Departments(Base):
    __tablename__ = "departments"

    id = sq.Column(sq.Integer, primary_key=True)
    department_name = sq.Column(sq.VARCHAR(200), nullable=False)

class Employees_Departments(Base):
    __tablename__ = "employees_departments"

    id = sq.Column(sq.Integer, primary_key=True)
    employee_id = sq.Column(sq.Integer, sq.ForeignKey("employees.id"), nullable=False)
    department_id = sq.Column(sq.Integer, sq.ForeignKey("departments.id"), nullable=False)

    employees = relationship(Employees, backref="employees_departments")
    departments = relationship(Departments, backref="employees_departments")

def create_tables(engine):
    Base.metadata.create_all(engine)

create_tables(engine)
Session = sessionmaker(bind=engine)
session = Session()

def add_test_employees():
    test_employees = ['Сотрудник Месяца',
                   'Тест Тестов',
                   'Кандидат на Увольнение',
                   ]
    for name in test_employees:
        employee = session.query(Employees).filter(Employees.full_name == name).first()
        if not employee:
            new_employee = Employees(full_name = name)
            session.add(new_employee)
    session.commit()

def add_departments():
    test_departments = ['Бухгалтерия',
                         'Отдел кадров',
                         ]
    
    for dept in test_departments:
        department = session.query(Departments).filter(Departments.department_name == dept).first()
        if not department:
            new_department = Departments(department_name = dept)
            session.add(new_department)
    session.commit()

def get_employees():
    employees = session.query(Employees).all()
    if employees:
        names = [name.full_name for name in employees]
        print(f"Список сотрудников компании: {', '.join(names)}")
    else:
        print("На данный момент в компании нет сотрудников")