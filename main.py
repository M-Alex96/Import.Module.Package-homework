from application.salary import calculate_salary
from application.db.people import add_test_employees, get_employees
from datetime import datetime
import sqlalchemy as sql

if __name__ == '__main__':
    print(f"Время выполнения операции: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    add_test_employees()
    get_employees()
    calculate_salary()