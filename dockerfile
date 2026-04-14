FROM python:3.10-slim
COPY ./requirements.txt ./requirements.txt
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "server.py"]

EXPOSE 8080