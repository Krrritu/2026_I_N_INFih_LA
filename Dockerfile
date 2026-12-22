FROM python:3.12-slim
WORKDIR /usr/src/hello_world_printer
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
COPY hello_world/ hello_world/
COPY main.py .
USER 10001
EXPOSE 5000
CMD ["python", "-m", "flask", "--app", "hello_world", "run", "--host=0.0.0.0"]
