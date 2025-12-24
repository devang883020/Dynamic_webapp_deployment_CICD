# 1️⃣ Use lightweight Python base image
FROM python:3.10-slim

# 2️⃣ Set working directory inside container
WORKDIR /app

# 3️⃣ Copy only requirements first (Docker cache optimization)
COPY app/requirements.txt .

# 4️⃣ Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5️⃣ Copy application code
COPY app/ .

# 6️⃣ Expose Flask port
EXPOSE 5000

# 7️⃣ Start the application
CMD ["python", "app.py"]
