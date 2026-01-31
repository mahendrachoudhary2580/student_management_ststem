from student.info import get_student_info
from student.result import show_result


def main():
    name, marks = get_student_info()
    show_result(name, marks)


main()