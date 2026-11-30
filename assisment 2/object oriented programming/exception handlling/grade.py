def get_grades(marks):
    if marks >=90:
        return "A+"
    elif marks >=80:
        return "A"
    elif marks >=70:
        return "B"
    elif marks >=60:
        return "B"
    else:
        return "fail"