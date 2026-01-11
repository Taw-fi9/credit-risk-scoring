# 1. Utiliser une version stable de Python
FROM python:3.9-slim

# 2. Définir le dossier de travail
WORKDIR /app

# 3. Installer uniquement le strict nécessaire
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 4. Copier les fichiers du projet
COPY requirements.txt .
COPY app.py .
COPY final_scoring_model.pkl .

# 5. Installer les bibliothèques Python
RUN pip install --no-cache-dir --default-timeout=1000 -r requirements.txt

# 6. Exposer le port
EXPOSE 8501

# 7. Lancer l'application via le module python 
ENTRYPOINT ["python", "-m", "streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]