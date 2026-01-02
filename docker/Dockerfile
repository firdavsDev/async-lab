FROM python:3.12-slim

WORKDIR /app

COPY lab /app/lab

RUN pip install uvloop
RUN pip install trio

CMD ["python", "-u", "lab/main.py"]
