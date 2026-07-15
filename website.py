from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>welcome to my first website</h1><p>Made with flask</p>"

if __name__ == "__main__":
    app.run(debug=True)