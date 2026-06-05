def read_file(file_path):
    """
    Reads content from a text file.

    Args:
        file_path (str): Path to input file

    Returns:
        str: File content
    """

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        return content

    except FileNotFoundError:
        print(f"Error: File not found -> {file_path}")
        return None

    except Exception as e:
        print(f"Unexpected Error: {e}")
        return None