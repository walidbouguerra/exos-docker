# Exercices Dockerfile – Progression

> Consigne générale : pour chaque exercice, tu écris un Dockerfile **complet**, tu commentes les lignes importantes, puis tu testes ton image avec `docker build` et `docker run`.

---

## Exercice 1 – « Hello Docker »

**Objectif :** comprendre le cycle `build` → `run` avec un Dockerfile minimal.

1. Crée un dossier `exo1-hello`.
2. À l’intérieur, crée un fichier `Dockerfile` qui :
   - utilise une image de base très légère (`alpine`),
   - affiche le texte `Hello Docker` quand on lance le conteneur.
3. Construis l’image avec un tag `hello-docker`.
4. Lance le conteneur pour vérifier le résultat.

> Bonus : fais une version avec `CMD` et une autre en surchargeant la commande au `docker run`.

---

## Exercice 2 – Containeriser un script Python

**Objectif :** utiliser `COPY`, `WORKDIR`, `CMD`.

1. Crée un dossier `exo2-python`.
2. Écris un script `app.py` qui affiche :
   - la phrase `Bonjour depuis Docker`,
   - puis la valeur d’une variable d’environnement `NAME` (avec une valeur par défaut si elle n’existe pas).
3. Écris un Dockerfile qui :
   - part de `python:3.12-slim`,
   - utilise un `WORKDIR` adapté,
   - copie le script dans l’image,
   - définit un `CMD` pour lancer `app.py`.
4. Construis l’image `python-hello`.
5. Teste :
   - sans variable d’environnement,
   - puis avec `-e NAME="TonPrénom"`.

---

## Exercice 3 – Application web simple

**Objectif :** ajouter `EXPOSE`, installer des dépendances, exécuter un serveur web.

1. Crée un petit projet web :
   - soit une mini API Node.js,
   - soit une micro API en Python (Flask, FastAPI),
   - soit une simple page servie par un serveur minimal.
2. Crée un Dockerfile qui :
   - utilise une image de base adaptée,
   - installe les dépendances (`RUN`),
   - copie le code (`COPY`),
   - définit le `WORKDIR`,
   - expose le port nécessaire (`EXPOSE`),
   - définit le `CMD` ou `ENTRYPOINT` de lancement.
3. Ajoute un `README.md` qui explique comment :
   - construire l’image (`docker build ...`),
   - lancer le conteneur (`docker run ...`),
   - tester l’application (URL à appeler).

---

## Exercice 4 – Variables d’environnement et .dockerignore

**Objectif :** utiliser `ENV`, comprendre `.dockerignore` et la notion de secrets.

Reprends l’application de l’exercice 3 et :

1. Ajoute au Dockerfile :
   - une variable `ENV APP_ENV=production`,
   - une variable `ENV PORT=3000` (ou celle utilisée par ton app).
2. Crée un fichier `.dockerignore` qui exclut au minimum :
   - `node_modules` ou `target` (selon ta techno),
   - `.git`, `.gitignore`,
   - les fichiers de config sensibles (`.env`, `*.log`).
3. Rebuild l’image et observe :
   - la taille de l’image,
   - la rapidité du build.

> Bonus : montre ce qu’il ne faut pas faire (mettre `.env` dans l’image) puis corrige avec `.dockerignore`.

---

## Exercice 5 – Multi-stage build

**Objectif :** séparer le build et le runtime pour réduire la taille de l’image.

1. Choisis une application :
   - Node.js avec TypeScript,
   - ou Java (Spring Boot, Maven/Gradle),
   - ou Go.
2. Écris un Dockerfile **multi-stage** :
   - Stage 1 : build (compilation, tests éventuels),
   - Stage 2 : image finale minimale, où tu copies seulement ce qui est nécessaire pour exécuter l’appli.
3. Compare :
   - la taille de l’image “simple” (un seul FROM),
   - la taille de l’image multi-stage.
4. Rédige quelques lignes de conclusion : ce que tu as gagné, ce que ça change pour la maintenance.

---

## Exercice 6 – CMD vs ENTRYPOINT (niveau avancé)

**Objectif :** bien comprendre la différence entre CMD et ENTRYPOINT.

1. Crée un Dockerfile qui :
   - utilise une image `alpine` ou `python`,
   - définit un `ENTRYPOINT` fixe (par ex. `["echo"]` ou `["python"]`),
   - définit un `CMD` par défaut (ex : un message ou un script).
2. Teste plusieurs commandes :
   - `docker run ton-image`,
   - `docker run ton-image "Autre message"`,
   - si tu as utilisé Python : `docker run ton-image autre_script.py`.
3. Écris, en 5 lignes max, ce que tu retiens de la différence entre les deux.

---

## Exercice 7 – Sécurité : utilisateur non-root (bonus)

**Objectif :** ne pas tout exécuter en root.

1. Reprends un de tes Dockerfiles précédents.
2. Ajoute :
   - la création d’un utilisateur applicatif (`RUN adduser` ou équivalent),
   - un `USER` pour lancer l’appli avec ce compte.
3. Vérifie que l’application démarre toujours correctement.
4. En quelques phrases, explique pourquoi c’est important pour la sécurité.
