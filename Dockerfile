FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip uninstall -y discord discord.py discord.py-self 2>/dev/null || true
RUN pip install --no-cache-dir --force-reinstall -r requirements.txt
COPY . .
CMD ["python", "main.py"]