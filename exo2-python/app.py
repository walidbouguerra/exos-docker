import os

# Récupère la variable d'environnement NAME, sinon "Invité"
name = os.getenv("NAME", "Invité")

print("Bonjour depuis Docker, " + name)