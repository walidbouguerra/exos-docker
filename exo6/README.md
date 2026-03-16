```
docker run exo6
docker run exo6 "Autre message"
```

ENTRYPOINT définit la commande principale du conteneur et elle est difficile à remplacer.
CMD fournit les arguments par défaut pour cette commande.
Lors d’un docker run, les arguments fournis remplacent CMD mais pas ENTRYPOINT.
Les deux sont souvent utilisés ensemble pour définir un comportement par défaut flexible.
Cela permet de garder une commande fixe tout en changeant facilement ses paramètres.
