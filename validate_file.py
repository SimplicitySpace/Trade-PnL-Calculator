import os


def validate_file(file_path):
    if os.path.isfile(file_path):
        file_info = os.stat(file_path)
        file_size = file_info.st_size
        if (file_size <= 0):
            raise ValueError(f"{file_path} appears to be empty")
        return file_path
        
        