import os

import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression


def train_and_save_model() -> None:
    # 1. Создаем синтетические данные (площадь, количество комнат -> цена)
    data = {
        "area": [30, 40, 50, 60, 70, 80, 90, 100],
        "rooms": [1, 1, 2, 2, 3, 3, 4, 4],
        "price": [3000000, 4000000, 5000000, 6000000, 7000000, 8000000, 9000000, 10000000],
    }
    df = pd.DataFrame(data)

    # 2. Признаки (X) и целевая переменная (y)
    x = df[["area", "rooms"]]
    y = df["price"]

    # 3. Обучаем модель
    model = LinearRegression()
    model.fit(x, y)

    # 4. Сохраняем модель
    os.makedirs("ml_model", exist_ok=True)
    model_path = "ml_model/house_price_model.pkl"
    joblib.dump(model, model_path)

    print(f"Модель успешно обучена и сохранена по пути: {model_path}")
    print(f"Коэффициенты: {model.coef_}, Свободный член: {model.intercept_}")


if __name__ == "__main__":
    train_and_save_model()
