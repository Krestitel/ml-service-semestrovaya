import os
from flask import Flask, render_template, request, redirect, url_for, flash, session, Response
from werkzeug.security import generate_password_hash, check_password_hash
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, template_folder='../templates', static_folder='../static')
app.secret_key = os.getenv("SECRET_KEY", "default_secret_key")

ML_API_URL = os.getenv("ML_API_URL", "http://127.0.0.1:8000")

users_db: dict[str, str] = {}


@app.route('/')
def index() -> Response:
    return redirect(url_for('login'))


@app.route('/register', methods=['GET', 'POST'])
def register() -> Response:
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in users_db:
            flash('Пользователь уже существует', 'danger')
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password)
        users_db[username] = hashed_password
        flash('Регистрация успешна! Войдите в систему.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login() -> Response:
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user_hash = users_db.get(username)
        if user_hash and check_password_hash(user_hash, password):
            session['username'] = username
            flash('Вы вошли в систему', 'success')
            return redirect(url_for('predict'))
        else:
            flash('Неверное имя пользователя или пароль', 'danger')

    return render_template('login.html')


@app.route('/logout')
def logout() -> Response:
    session.pop('username', None)
    flash('Вы вышли из системы', 'info')
    return redirect(url_for('login'))


@app.route('/predict', methods=['GET', 'POST'])
def predict() -> Response:
    if 'username' not in session:
        flash('Пожалуйста, войдите в систему', 'warning')
        return redirect(url_for('login'))

    prediction = None
    if request.method == 'POST':
        try:
            area = float(request.form['area'])
            rooms = int(request.form['rooms'])

            response = requests.post(
                f"{ML_API_URL}/predict",
                json={"area": area, "rooms": rooms},
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            prediction = data.get("predicted_price")

            flash(f'Предсказанная цена: {prediction:,.2f} руб.', 'success')

        except requests.exceptions.RequestException as e:
            flash(f'Ошибка при запросе к ML API: {e}', 'danger')
        except ValueError:
            flash('Пожалуйста, введите корректные числовые значения', 'danger')

    return render_template('predict.html', prediction=prediction)


@app.route('/history')
def history() -> Response:
    if 'username' not in session:
        flash('Пожалуйста, войдите в систему', 'warning')
        return redirect(url_for('login'))

    return render_template('history.html', history=[])


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)