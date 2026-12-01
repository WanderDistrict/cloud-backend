# файл app.py — положить в корень репозитория cloud-backend
import os
import random
from flask import Flask, jsonify, request
from flask_cors import CORS
from supabase import create_client
 
app = Flask(__name__)
CORS(app)  # разрешаем запросы с другого домена (GitHub Pages)
app.json.ensure_ascii = False  # чтобы русский текст в ответах был читаемым
 
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

 
supabase = None
if SUPABASE_URL and SUPABASE_KEY:
    supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
 
 
@app.get("/")
def home():
    return jsonify({"status": "ok", "message": "Бэкенд работает"})
 
 
@app.get("/stats")
def stats():
    # Считаем, сколько всего задач в таблице tasks
    if supabase is None:
        return jsonify({"error": "Supabase не настроен"}), 500
    result = supabase.table("tasks").select("id", count="exact").execute()
    return jsonify({"total_tasks": result.count})
 
 
@app.post("/echo")
def echo():
    data = request.get_json(silent=True) or {}
    return jsonify({"you_sent": data})


@app.get("/hello")
def hello():
    name = request.args.get("name", "гость")
    return jsonify({"hello": name})
 

@app.post("/describe")
def describe():
    data = request.get_json(silent=True) or {}
    product = data.get("product", "").strip()
    if not product:
        return jsonify({
            "error": "Введите название товара"
        }), 400
    templates = [
        f"{product} — отличный выбор для повседневного использования.",
        f"Познакомьтесь с товаром «{product}». Практичный вариант для себя или в подарок.",
        f"{product} — интересное решение для тех, кто ценит удобство.",
        f"Обратите внимание на товар «{product}». Он может стать приятным приобретением."
    ]
    description = random.choice(templates)
    return jsonify({
        "description": description
    })




if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
