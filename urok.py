from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Привет, это тестовый сайт</h1>"

@app.route("/bio")
def bio():
    return "<b><h3>Немного о нас</h3></b>"

@app.route("/contacts")
def contacts():
    return "<b><h3>Мы делаем репозиторий</h3></b>"

if __name__ == "__main__":
    app.run(debug=True)