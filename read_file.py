# read_file.py

def read_data():
    try:
        with open("data.txt", "r") as file:
            content = file.read()
            print("File content::::\n")
            print(content)
    except FileNotFoundError:
        print("data.txt does not exist. Run write_file.py first.")

if __name__ == "__main__":
    read_data()
