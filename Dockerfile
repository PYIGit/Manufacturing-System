FROM python:3.12-slim

WORKDIR /workspace

RUN pip install uv

COPY . .

CMD ["bash"]