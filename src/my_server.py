from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs


class MyClass(BaseHTTPRequestHandler):
    """Класс для обработки входящих на сервер сообщений"""

    def do_GET(self) -> None:
        """Метод для обработки входящих get-запросов"""
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        with open("../templates/contacts.html", "r", encoding="utf-8") as file:
            contacts = file.read()
        self.wfile.write(contacts.encode("utf-8"))

    def do_POST(self) -> None:
        """Метод для обработки входящих post-запросов с выводом в консоль данных, переданных пользователем"""
        content_length = int(self.headers["Content-Length"])
        content = self.rfile.read(content_length)
        decoded_content = parse_qs(content.decode("utf-8"))
        print(decoded_content)
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=UTF-8")
        self.end_headers()
        self.wfile.write(bytes("{'message': 'POST запрос обработан'}", "utf-8"))


if __name__ == "__main__":
    hostServer = "localhost"
    serverPort = 8080
    my_server = HTTPServer((hostServer, serverPort), MyClass)
    try:
        print(f"Сервер {hostServer} в работе. Порт: {serverPort}")
        my_server.serve_forever()
    except KeyboardInterrupt:
        pass
    my_server.server_close()
    print("Работа сервера приостановлена")
