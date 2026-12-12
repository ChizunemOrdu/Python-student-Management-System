import json
import os
import threading

DATABASE = "students.json"
lock = threading.Lock()


def initialize():
    if not os.path.exists(DATABASE):
        with open(DATABASE, "w") as file:
            json.dump([], file)


def load_students():
    with open(DATABASE, "r") as file:
        return json.load(file)


def save_students(data):
    with open(DATABASE, "w") as file:
        json.dump(data, file, indent=4)


def create_student(name, email):
    with lock:
        students = load_students()

        student_id = 1
        if students:
            student_id = students[-1]["id"] + 1

        student = {
            "id": student_id,
            "name": name,
            "email": email
        }

        students.append(student)
        save_students(students)

        return student


def read_student(student_id):
    students = load_students()

    for student in students:
        if student["id"] == student_id:
            return student

    return None


def read_all():
    return load_students()


def update_student(student_id, name, email):
    with lock:
        students = load_students()

        for student in students:
            if student["id"] == student_id:
                student["name"] = name
                student["email"] = email

                save_students(students)
                return student

    return None


def delete_student(student_id):
    with lock:
        students = load_students()

        new_list = []

        deleted = None

        for student in students:
            if student["id"] == student_id:
                deleted = student
            else:
                new_list.append(student)

        save_students(new_list)

        return deleted
