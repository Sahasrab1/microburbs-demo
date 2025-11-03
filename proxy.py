from flask import Flask, request
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

@app.get("/proxy")
def proxy():
    suburb = request.args.get("suburb", "Belmont North")
    r = requests.get(
        "https://www.microburbs.com.au/report_generator/api/suburb/properties",
        params={"suburb": suburb},
        headers={"Authorization": "Bearer test", "Content-Type": "application/json"},
        timeout=20
    )
    return (r.content, r.status_code, {"Content-Type": "application/json"})

if __name__ == "__main__":
    app.run(port=5050, debug=True)
