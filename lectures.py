import os

LECTURES = {
    "lecture1_module1": {
        "file": "data/lectures/l1/lecture1_module1.txt", "next": "lecture1_module2",
    },
    "lecture1_module2": {
        "file": "data/lectures/l1/lecture1_module2.txt", "next": "lecture1_module3",
    },
    "lecture1_module3": {
        "file": "data/lectures/l1/lecture1_module3.txt", "next_lecture": "lecture2_module1",
    },
    "lecture2_module1": {
        "file": "data/lectures/l2/lecture2_module1.txt", "next": "lecture2_module2",
    },
    "lecture2_module2": {
        "file": "data/lectures/l2/lecture2_module2.txt", "next": "lecture2_module3",
    },
    "lecture2_module3": {
        "file": "data/lectures/l2/lecture2_module3.txt", "next_lecture": "lecture_finish",
    },
    "lecture_finish": {
        "file": "data/lectures/lecture_finish.txt", "course": "lecture_finish",
    },
    # і так далі...
}

def read_lecture(module_key):
    path = LECTURES.get(module_key, {}).get("file")
    if not path or not os.path.exists(path):
        return "Контент модуля не знайдено!"
    with open(path, encoding="utf-8") as f:
        return f.read()