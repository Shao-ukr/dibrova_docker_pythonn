import os

VARIABLE_NAME = "STUDENT_SURNAME"

surname = os.getenv(VARIABLE_NAME)

if surname:
    print(f"Значення змінної {VARIABLE_NAME}: {surname}")
else:
    print(f"Змінна {VARIABLE_NAME} відсутня.")