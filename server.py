import socket
import threading
import json
import database

HOST = "127.0.0.1"
PORT = 8000

database.initialize()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen(5)

print("=" * 60)
print("TCP CRUD SERVER")
print("=" * 60)
print(f"Listening on {HOST}:{PORT}")


def process_command(command):

    parts = command.strip().split()

    if not parts:
        return "ERROR Empty command"

    action = parts[0].upper()

    try:

        if action == "CREATE":

            if len(parts) < 3:
                return "ERROR Usage: CREATE name email"

            student = database.create_student(parts[1], parts[2])
            return f"SUCCESS Student created with ID {student['id']}"

        elif action == "READ":

            if len(parts) != 2:
                return "ERROR Usage: READ id"

            student = database.read_student(int(parts[1]))

            if student:
                return json.dumps(student)

            return "ERROR Student not found"

        elif action == "LIST":

            return json.dumps(database.read_all())

        elif action == "UPDATE":

            if len(parts) < 4:
                return "ERROR Usage: UPDATE id name email"

            student = database.update_student(
                int(parts[1]),
                parts[2],
                parts[3]
            )

            if student:
                return "SUCCESS Student updated"

            return "ERROR Student not found"

        elif action == "DELETE":

            if len(parts) != 2:
                return "ERROR Usage: DELETE id"

            deleted = database.delete_student(int(parts[1]))

            if deleted:
                return "SUCCESS Student deleted"

            return "ERROR Student not found"

        elif action == "QUIT":
            return "QUIT"

        return "ERROR Unknown command"

    except Exception as error:
        return f"ERROR {error}"


def handle_client(client, address):

    print(f"\nConnected: {address}")

    client.send(b"Welcome to TCP CRUD Server\n")

    while True:

        data = client.recv(1024)

        if not data:
            break

        command = data.decode()

        print(f"{address} -> {command}")

        response = process_command(command)

        if response == "QUIT":
            client.send(b"Goodbye!")
            break

        client.send(response.encode())

    client.close()
    print(f"Disconnected: {address}")


try:

    while True:

        client, address = server.accept()

        threading.Thread(
            target=handle_client,
            args=(client, address),
            daemon=True
        ).start()

except KeyboardInterrupt:

    print("\nShutting down server...")

finally:

    server.close()
