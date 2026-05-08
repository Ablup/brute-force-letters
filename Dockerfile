FROM python:3.9-slim
RUN pip install pycryptodome
WORKDIR /app
COPY . .
ENTRYPOINT ["python", "brucey.py"]