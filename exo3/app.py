from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask in Docker!"

if __name__ == "__main__":
    # le host=0.0.0.0 permet d'être accessible depuis le conteneur
    app.run(host="0.0.0.0", port=5000)