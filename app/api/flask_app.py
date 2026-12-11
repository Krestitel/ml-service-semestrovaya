import json
import os
from typing import Any

import requests
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, session, url_for
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import check_password_hash, generate_password_hash

from app.domain.models import Prediction, User
from app.infrastructure.database import SessionLocal

load_dotenv()

app = Flask(__name__, template_folder="../templates", static_folder="../static")
app.secret_key = os.getenv("SECRET_KEY", "default_secret_key")

csrf = CSRFProtect()
csrf.init_app(app)

ML_API_URL = os.getenv("ML_API_URL", "http://127.0.0.1:8000")


@app.route("/")
def index() -> Any:
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register() -> Any:
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = SessionLocal()
        user = db.query(User).filter(User.username == username).first()
        if user:
            flash("Пользователь уже существует", "danger")
            db.close()
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)
        new_user = User(username=username, hashed_password=hashed_password)
        db.add(new_user)
        db.commit()
        db.close()

        flash("Регистрация успешна! Войдите в систему.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login() -> Any:
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = SessionLocal()
        user = db.query(User).filter(User.username == username).first()
        db.close()

        if user and check_password_hash(user.hashed_password, password):  # type: ignore
            session["username"] = username
            session["user_id"] = user.id
            flash("Вы вошли в систему", "success")
            return redirect(url_for("predict"))
        else:
            flash("Неверное имя пользователя или пароль", "danger")

    return render_template("login.html")


@app.route("/logout")
def logout() -> Any:
    session.pop("username", None)
    session.pop("user_id", None)
    flash("Вы вышли из системы", "info")
    return redirect(url_for("login"))


@app.route("/predict", methods=["GET", "POST"])
def predict() -> Any:
    if "username" not in session:
        flash("Пожалуйста, войдите в систему", "warning")
        return redirect(url_for("login"))

    prediction = None
    if request.method == "POST":
        try:
            area = float(request.form["area"])
            rooms = int(request.form["rooms"])

            response = requests.post(
                f"{ML_API_URL}/predict", json={"area": area, "rooms": rooms}, timeout=10
            )
            response.raise_for_status()
            data = response.json()
            prediction = data.get("predicted_price")

            db = SessionLocal()
            new_prediction = Prediction(
                user_id=session["user_id"],
                input_data=json.dumps({"area": area, "rooms": rooms}),
                prediction=prediction,
            )
            db.add(new_prediction)
            db.commit()
            db.close()

            flash(f"Предсказанная цена: {prediction:,.2f} руб.", "success")

        except requests.exceptions.RequestException as e:
            flash(f"Ошибка при запросе к ML API: {e}", "danger")
        except ValueError:
            flash("Пожалуйста, введите корректные числовые значения", "danger")

    return render_template("predict.html", prediction=prediction)


@app.route("/history")
def history() -> Any:
    if "username" not in session:
        flash("Пожалуйста, войдите в систему", "warning")
        return redirect(url_for("login"))

    # --- ОТЛАДКА ---
    print(f"!!! SESSION USER_ID: {session.get('user_id')}")
    # --------------

    db = SessionLocal()
    predictions = (
        db.query(Prediction)
        .filter(Prediction.user_id == session["user_id"])
        .order_by(Prediction.created_at.desc())
        .all()
    )
    db.close()

    return render_template("history.html", history=predictions)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
