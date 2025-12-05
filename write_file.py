# write_file.py

def write_data():
    with open("data.txt", "w") as file:
        file.write("Hello!\n")
        file.write("This is a sample file created using Python.\n")
        file.write("You can read this file using read_file.py.\n")

    print("Data written to data.txt successfully!")

if __name__ == "__main__":
    write_data()
