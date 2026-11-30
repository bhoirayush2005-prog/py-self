def calculate_bonus(salary):
    if salary <= 50000:
        return salary * 0.1
    elif salary >= 50000:
        return salary * 0.05
    else:
        print("no bonus for you")