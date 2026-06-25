FROM python:3.12-slim@sha256:adc05bebf0aea35fc6e991ead1d5926d15c1c57fc9de17e8af1898e7bde5fbee

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log