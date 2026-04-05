def fetch_data():
    with open("data/sample_leaks.txt", "r") as file:
        return file.readlines()