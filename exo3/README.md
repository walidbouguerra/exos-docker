# Exercice 3 – Application Web Docker

## Construire l'image

```bash
docker build -t flask-hello .
```

## Lancer le conteneur

```bash
docker run -p 5000:5000 flask-hello
```

## Tester l'application

```bash
curl http://localhost:5000/
```
