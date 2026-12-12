import socket

HOST = "127.0.0.1"
PORT = 8000


def display_menu():
    print("\n" + "=" * 45)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Register New Student")
    print("2. View Student Information")
    print("3. View All Students")
    print("4. Update Student Information")
    print("5. Delete Student Record")
    print("6. Exit")
    print("=" * 45)


def main():

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))

        print(client.recv(1024).decode())

        while True:

            display_menu()

            choice = input("Enter your choice: ")

            if choice == "1":
                name = input("Enter student name: ")
                email = input("Enter student email: ")

                command = f"CREATE {name} {email}"

            elif choice == "2":
                student_id = input("Enter student ID: ")

                command = f"READ {student_id}"

            elif choice == "3":
                command = "LIST"

            elif choice == "4":
                student_id = input("Enter student ID: ")
                name = input("Enter new name: ")
                email = input("Enter new email: ")

                command = f"UPDATE {student_id} {name} {email}"

            elif choice == "5":
                student_id = input("Enter student ID: ")

                command = f"DELETE {student_id}"

            elif choice == "6":
                command = "QUIT"

            else:
                print("Invalid choice! Please select 1-6.")
                continue

            client.sendall(command.encode())

            response = client.recv(4096).decode()

            print("\nServer Response:")
            print(response)

            if command == "QUIT":
                break

    except ConnectionRefusedError:
        print("Unable to connect. Please ensure the server is running.")

    except OSError as error:
        print(f"Connection error: {error}")

    finally:
        client.close()
        print("Client connection closed.")


if __name__ == "__main__":
    main()
