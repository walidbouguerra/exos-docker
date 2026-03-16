# Image Python légère
FROM python:3.12-slim

# Variables d'environnement
ENV APP_ENV=production
ENV PORT=5000

# Définir le répertoire de travail
WORKDIR /app

# Installer les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code de l'application
COPY app.py .

# Exposer le port pour le conteneur
EXPOSE 5000

# Lancer l'application
CMD ["python", "app.py"]