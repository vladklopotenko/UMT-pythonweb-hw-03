# UMT-pythonweb-hw-03

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

The app will be available at `http://127.0.0.1:3000`.

## Run with Docker

```bash
docker compose up --build
```

## Routes

- `/` - home page
- `/message.html` - form page
- `/message` - POST handler
- `/read` - page with saved messages
