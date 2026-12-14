
import socket
import os


def start_server():
    server = socket.socket()
    server.bind(("localhost", 12345))
    server.listen(1)

    print("Сервер запущен. Ожидание клиента...")

    conn, addr = server.accept()
    print("Клиент подключился!")

    filename = conn.recv(1024).decode()

    if os.path.exists(filename):
        conn.send(b"OK")

        filesize = os.path.getsize(filename)
        conn.send(str(filesize).encode().ljust(1024))

        with open(filename, "rb") as file:
            while True:
                data = file.read(1024)

                if not data:
                    break

                conn.sendall(data)

        print("Файл отправлен!")

    else:
        conn.send(b"ERROR")
        print("Файл не найден!")

    conn.close()
    server.close()


if __name__ == "__main__":
    start_server()
