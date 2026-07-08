FROM python:3.12-slim-bookworm@sha256:73153f9717b196aa5a27bc9cc5402686217b421a121c6596b98ec454a5fcbf11

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
