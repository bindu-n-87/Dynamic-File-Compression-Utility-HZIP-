import os


def save_extracted_file(
    output_folder,
    filename,
    data
):

    os.makedirs(
        output_folder,
        exist_ok=True
    )

    path = os.path.join(
        output_folder,
        filename
    )

    with open(path, "wb") as file:
        file.write(data)