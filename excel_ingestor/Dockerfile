FROM python:3.11-slim
WORKDIR /app
RUN pip install --upgrade pip && \
    pip install pandas elasticsearch==8.13.0 python-calamine openpyxl
COPY excel_ingestor.py .
CMD ["python", "excel_ingestor.py"]
