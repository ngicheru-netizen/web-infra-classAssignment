from http.server import HTTPServer
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse
from urllib.parse import parse_qs

# Create a simple api endpoint for the three math operations
# add, subtract, multiply


# def add(a,b):
# return a+b

# GET http://localhost:5000/add?a=5&b=3

# result: {'a':4, 'b':3, 'operation':'addition', 'result': 8}

# You are going to use the builtin HTTP_Server library
# Read how to use it, but don't vibecode the whole thing


# NG - using 5001 because 5000
# is being used by my Mac's AirPlay and HandOff


class httphandler(BaseHTTPRequestHandler):
    def do_GET(self):
        operators = {"/add", "/subtract", "/multiply"}

        self.send_response(200)
        self.end_headers()
        url = urlparse(self.path)
        query = url.query
        parsed = parse_qs(query)

        print(parsed)
        print(query)
        print(url)

        a = int(parsed["a"][0])
        b = int(parsed["b"][0])


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def run(server_class=HTTPServer, handler_class=httphandler):
    server_address = ("", 5001)
    httpd = server_class(server_address, handler_class)
    httpd.serve_forever()


if __name__ == "__main__":
    run()
