FROM python:3.10

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir pandas scikit-learn mlflow flask joblib

EXPOSE 5000

CMD ["python", "train.py"]
