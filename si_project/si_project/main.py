from flask import Flask
site = Flask(__name__)

@site.route("/")
def home():
    return "<h1>Mehmed</h1>"

if __name__ == "__main__":
    site.run(debug=True)