FROM python:3.11-alpine

WORKDIR /app

RUN pip install --no-cache-dir Flask

COPY . /app

EXPOSE 5001

ENTRYPOINT ["python"]
CMD ["inventory_service.py"]
