# importing packages
from flask import Flask, request, make_response

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def hello_world():
    if request.method == "POST":
        return "<h1>Hello, POST!</h1>", 201
    elif request.method == "GET":
        return "<h1>Hello, GET!</h1>", 200
    return "No display method", 404

# @app.route("/hello/<name>")
# def hello(name):
#     return f"Hello {name}"

# @app.route("/add/<int:num1>/<int:num2>")
# def add(num1, num2):
#     return f"{num1} + {num2} = {num1 + num2}"

# @app.route("/params")
# def params():
#     if "name" in request.args.keys():
#         name = request.args.get("name")
#         return f"Hello {name}"
#     return "No name"


# @app.route("/craft")
# def craft():
#    response = make_response()
#    response.data = "Hello World"
#    response.status_code = 200
#    response.headers["Content-Type"] = "text/plain"
#    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5555, debug=True)