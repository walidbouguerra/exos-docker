# Stage 1 : build
FROM node:20 AS builder

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

RUN npm run build


# Stage 2 : runtime
FROM node:20-slim

WORKDIR /app

# créer un utilisateur non-root
RUN useradd -m appuser

COPY package*.json ./
RUN npm install --omit=dev

COPY --from=builder /app/dist ./dist

# changer le propriétaire des fichiers
RUN chown -R appuser:appuser /app

# utiliser l'utilisateur non-root
USER appuser

EXPOSE 3000

CMD ["node", "dist/app.js"]