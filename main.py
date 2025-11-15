from modules.send_request import *
from modules.write_file import *


def main():
    url = input("Enter website url: ")

    content = send(url)
    if content is not None:
        write(content)
        print("File writed successfully!")
    else:
        print("Failed to retrieve content from the website.")

if __name__ == "__main__":
    main()