from flask import flask

app = flask(_name_)

@app.route("/")
def home():
    return "Привет, это тестовый сайт"

if __name__ == "__main__":
    app.run(debug=True)