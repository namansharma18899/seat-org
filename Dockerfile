FROM python:3.12-slim

COPY app.py .

ENTRYPOINT ["python"]
CMD ["app.py"]