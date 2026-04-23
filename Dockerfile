FROM python:3.12-slim
WORKDIR /app
COPY check_status.py .
RUN pip install requests psycopg2-binary
CMD ["python3", "check_status.py"]
