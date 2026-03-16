# Exercice 5 – Application Web Docker

## Construire les images

```bash
docker build -f Dockerfile.simple -t node-simple .
docker build -t node-multistage .
```

## Comparer les tailles d'images

```bash
docker images
```

simple : 410 MB > multi : 88MB

## Lancer le conteneur

```bash
docker run -p 3000:3000 node-multistage
```

## Tester l'application

```bash
curl http://localhost:3000/
```
