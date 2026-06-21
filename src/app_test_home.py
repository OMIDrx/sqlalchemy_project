from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine('sqlite:///students.db')

base = declarative_base()


class student(base):
    __tablename__ = 'student'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    score = Column(Float)


base.metadata.create_all(engine)

session = sessionmaker(bind=engine)
sessionlocal = session()


def add_student():
    name = input('name : ')
    score = float(input('score : '))

    new_student = student(name=name, score=score)

    sessionlocal.add(new_student)
    sessionlocal.commit()

    print('student added')


def show_students():
    students = sessionlocal.query(student).all()

    if students:
        for s in students:
            print('-' * 20)
            print('id :', s.id)
            print('name :', s.name)
            print('score :', s.score)
    else:
        print('no student found')


def update_student():
    student_id = int(input('enter id : '))

    s = sessionlocal.query(student).filter_by(id=student_id).first()

    if s:
        s.name = input('new name : ')
        s.score = float(input('new score : '))

        sessionlocal.commit()

        print('student updated')

    else:
        print('student not found')


def delete_student():
    student_id = int(input('enter id : '))

    s = sessionlocal.query(student).filter_by(id=student_id).first()

    if s:
        sessionlocal.delete(s)
        sessionlocal.commit()

        print('student deleted')

    else:
        print('student not found')


while True:
    print('choose your number\n')
    print('1.add')
    print('2.show')
    print('3.update')
    print('4.delete')
    print('5.exit')

    choice = input('choose : ')

    if choice == '1':
        add_student()

    elif choice == '2':
        show_students()

    elif choice == '3':
        update_student()

    elif choice == '4':
        delete_student()

    elif choice == '5':
        break

    else:
        print('wrong choice')

sessionlocal.close()