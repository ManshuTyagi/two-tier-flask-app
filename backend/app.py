import os
from flask import Flask, jsonify, request, render_template, redirect, url_for, flash
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from models import Base, Item

# Load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

# MySQL env vars
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppass")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL, echo=False, pool_pre_ping=True)
SessionLocal = scoped_session(sessionmaker(bind=engine, autoflush=False, autocommit=False))

# Create tables if not exists
Base.metadata.create_all(engine)

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-me")

@app.teardown_appcontext
def remove_session(exception=None):
    SessionLocal.remove()

# --- Web UI ---
@app.route("/", methods=["GET", "POST"])
def index():
    session = SessionLocal()
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            flash("Please enter a name.", "error")
        else:
            item = Item(name=name)
            session.add(item)
            session.commit()
            flash("Item added!", "success")
        return redirect(url_for("index"))

    items = session.query(Item).order_by(Item.id.desc()).all()
    return render_template("index.html", items=items)

@app.post("/delete/<int:item_id>")
def delete_item(item_id):
    session = SessionLocal()
    obj = session.get(Item, item_id)
    if obj:
        session.delete(obj)
        session.commit()
        flash("Item deleted.", "success")
    else:
        flash("Item not found.", "error")
    return redirect(url_for("index"))

# --- API Endpoints ---
@app.get("/api/items")
def list_items():
    session = SessionLocal()
    items = session.query(Item).order_by(Item.id.desc()).all()
    return jsonify([{"id": i.id, "name": i.name, "created_at": i.created_at.isoformat()} for i in items])

@app.post("/api/items")
def create_item():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    if not name:
        return jsonify({"error": "Missing 'name'"}), 400
    session = SessionLocal()
    item = Item(name=name)
    session.add(item)
    session.commit()
    return jsonify({"id": item.id, "name": item.name, "created_at": item.created_at.isoformat()}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
