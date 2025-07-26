import os

LECTURES = {
    "lecture1_module1": "data/lectures/l1/lecture1_module1.txt",
    "lecture1_module2": "data/lectures/l1/lecture1_module2.txt",
    "lecture1_module3": "data/lectures/l1/lecture1_module3.txt",
}


def read_lecture(module_key):
    path = LECTURES.get(module_key)
    if not path or not os.path.exists(path):
        return "Контент модуля не знайдено!"
    with open(path, encoding="utf-8") as f:
        return f.read()