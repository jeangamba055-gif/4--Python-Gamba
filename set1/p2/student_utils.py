"""Reusable functions for student grade calculations."""


def calculate_average(grades):
    if not grades:
        raise ValueError("The grades list cannot be empty.")
    return sum(grades) / len(grades)


def get_status(grades):
    if calculate_average(grades) >= 75:
        return "PASSED"
    return "FAILED"


def get_highest(grades):
    if not grades:
        raise ValueError("The grades list cannot be empty.")
    return max(grades)


def get_lowest(grades):
    if not grades:
        raise ValueError("The grades list cannot be empty.")
    return min(grades)


if __name__ == "__main__":
    print("student_utils module is ready to be imported.")
