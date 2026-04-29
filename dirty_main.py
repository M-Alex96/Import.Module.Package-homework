from application.salary import *
from application.db.people import *
from datetime import *
import sqlalchemy as sql

if __name__ == '__main__':
    print(f"Время выполнения операции: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    add_test_employees()
    get_employees()
    calculate_salary()