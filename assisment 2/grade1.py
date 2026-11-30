# - Marks 90 or above: A
# - Marks 75–89: B
# - Marks 60–74: C
# - Below 60: D

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "D"