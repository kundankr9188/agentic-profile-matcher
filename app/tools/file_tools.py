import os


def read_text_file(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def load_resumes(resume_folder: str = "app/data/resumes"):
    resumes = []

    if not os.path.exists(resume_folder):
        return resumes

    for filename in os.listdir(resume_folder):
        if filename.endswith(".txt"):
            file_path = os.path.join(resume_folder, filename)
            content = read_text_file(file_path)

            resumes.append({
                "candidate_id": filename.replace(".txt", ""),
                "filename": filename,
                "content": content
            })

    return resumes