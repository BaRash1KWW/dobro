
import socket


def start_client():
    client = socket.socket()
    client.connect(("localhost", 12345))

    filename = input("Введите имя файла: ")
    client.send(filename.encode())

    answer = client.recv(1024)

    if answer == b"OK":
        filesize = int(client.recv(1024).decode().strip())

        received = 0

        with open("downloaded_" + filename, "wb") as file:
            while received < filesize:
                data = client.recv(1024)

                if not data:
                    break

                file.write(data)
                received += len(data)

                progress = received / filesize * 100
                print(f"\rЗагрузка: {progress:.1f}%", end="")

        print("\nФайл получен!")

    else:
        print("Файл не найден на сервере!")

    client.close()


if __name__ == "__main__":
    start_client()