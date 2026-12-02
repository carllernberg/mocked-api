# Använder en lättviktsversion av Python 3.11
FROM python:3.11-slim

# Sätter arbetskatalogen i containern
WORKDIR /app

# Kopierar requirements-filen först för att utnyttja Docker-cache
COPY requirements.txt .

# Installerar beroenden
# --no-cache-dir håller nere storleken på imagen
RUN pip install --no-cache-dir -r requirements.txt

# Kopierar applikationskoden
COPY app.py .

# Exponerar port 5000 så att WSO2 kan nå appen
EXPOSE 5000

# Startar applikationen
# Vi använder python app.py eftersom uvicorn-starten finns inbyggd i koden
CMD ["python", "app.py"]