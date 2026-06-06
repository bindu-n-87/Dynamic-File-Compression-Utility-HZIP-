import os


def get_all_files(folder_path):

    files = []

    for file_name in os.listdir(folder_path):

        full_path = os.path.join(
            folder_path,
            file_name
        )

        if os.path.isfile(full_path):
            files.append(full_path)

    return files