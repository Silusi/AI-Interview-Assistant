def read_resume(file_path):
    try:
        with open(file_path, "r") as file:
            content = file.read()

        return content

    except FileNotFoundError:
        print("Resume file not found.")
        return None