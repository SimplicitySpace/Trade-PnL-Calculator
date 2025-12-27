from pathlib import Path


from pathlib import Path


def open_file(file_name="data_house.csv"):
    """
    Opens a CSV file relative to the script location.
    Defaults to 'data_house.csv' if no file name is provided.
    """
    base_dir = Path(__file__).resolve().parent
    file_path = base_dir / file_name

    if not file_path.exists():
        raise FileNotFoundError(
            f"File '{file_name}' does not exist in {base_dir}")
    return file_path
