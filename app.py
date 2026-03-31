import json
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote_plus

from flask import Flask, redirect, render_template, request

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
STORAGE_DIR = BASE_DIR / "storage"
DATA_FILE = STORAGE_DIR / "data.json"


def ensure_storage() -> None:
    STORAGE_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("{}", encoding="utf-8")


def load_messages() -> dict:
    ensure_storage()
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8") or "{}")
    except json.JSONDecodeError:
        return {}


def save_message(username: str, message: str) -> None:
    data = load_messages()
    data[str(datetime.now())] = {
        "username": username,
        "message": message,
    }
    DATA_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def parse_form_data(raw_data: bytes) -> dict[str, str]:
    parsed = {}
    for pair in raw_data.decode("utf-8").split("&"):
        if not pair:
            continue
        key, _, value = pair.partition("=")
        parsed[key] = unquote_plus(value)
    return parsed


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/index.html")
def index_page():
    return render_template("index.html")


@app.route("/message.html")
def message_page():
    return render_template("message.html")


@app.route("/message", methods=["POST"])
def message_handler():
    form_data = parse_form_data(request.get_data())
    save_message(
        username=form_data.get("username", ""),
        message=form_data.get("message", ""),
    )
    return redirect("/read")


@app.route("/read")
def read_messages():
    return render_template("read.html", messages=load_messages())


@app.errorhandler(404)
def not_found(error):
    return render_template("error.html"), 404


if __name__ == "__main__":
    ensure_storage()
    app.run(host="0.0.0.0", port=3000)
