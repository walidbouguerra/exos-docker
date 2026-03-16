# Exercice 7

## Construire l'images

```bash
docker build -t node-secure .
```

## Lancer le conteneur

```bash
docker run -p 3000:3000 node-secure
```

## Tester l'application

```bash
docker run -it node-secure whoami
curl http://localhost:3000/
```

Par défaut, les conteneurs Docker s’exécutent en tant que root, ce qui peut représenter un risque de sécurité.
Si une application est compromise, un attaquant pourrait obtenir des privilèges élevés dans le conteneur.
Utiliser un utilisateur non-root limite ces privilèges et réduit les impacts d’une attaque.
C’est une bonne pratique recommandée pour sécuriser les applications conteneurisées.
