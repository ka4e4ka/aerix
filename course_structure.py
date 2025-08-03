import os

def build_course_structure():
    base_path = "data/lectures"
    course = {}
    for lecture_folder in sorted(os.listdir(base_path)):
        # Пропускаємо службові папки
        if lecture_folder.startswith("__") or not lecture_folder.startswith("lecture"):
            continue
        lecture_path = os.path.join(base_path, lecture_folder)
        if not os.path.isdir(lecture_path):
            continue
        modules = []
        for fname in sorted(os.listdir(lecture_path)):
            if fname.endswith(".txt"):
                idx = len(modules) + 1
                module_id = f"{lecture_folder}_module{idx}"
                modules.append({
                    "module_id": module_id,
                    "path": os.path.join(lecture_path, fname),
                    "filename": fname,
                    "title": f"{lecture_folder.title()} Модуль {idx}"
                })
        pdf_file = next((f for f in os.listdir(lecture_path) if f.endswith(".pdf")), None)
        course[lecture_folder] = {
            "modules": modules,
            "pdf": os.path.join(lecture_path, pdf_file) if pdf_file else None,
            "title": lecture_folder.title()
        }
    return course
