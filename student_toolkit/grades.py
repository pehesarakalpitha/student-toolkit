
def calculate_percentage(obtained, total):
    if total <= 0:
        raise ValueError("Total marks must be positive")
    if obtained < 0 or obtained > total:
        raise ValueError("Obtained marks must be between 0 and total")

    return (obtained / total) * 100


def calculate_grade(percentage):
    if not 0 <= percentage <= 100:
        raise ValueError("Percentage must be between 0 and 100")

    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"
