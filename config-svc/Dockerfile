FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install aioredis etcd3aio
CMD ["python", "main.py"]
