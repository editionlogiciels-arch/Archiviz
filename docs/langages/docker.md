# Analyse Docker avec Archiviz

Archiviz analyse les fichiers Docker et Docker Compose en extrayant les conteneurs, services et leurs relations.

## Composants détectés

### Fichiers
- `Dockerfile` - Fichiers de construction d'images
- `docker-compose.yml` - Fichiers de composition
- `docker-compose.yaml` - Fichiers de composition (alternative)

### Images
- Images de base (`FROM python:3.9`)
- Images construites
- Tags et versions

### Conteneurs
- Services Docker Compose
- Définitions de conteneurs
- Ports exposés
- Volumes montés

### Réseaux
- Réseaux définis
- Connexions entre services

## Relations détectées

- **Dépendances d'images** : Relations via les instructions FROM
- **Dépendances de services** : Relations via `depends_on` dans docker-compose
- **Réseaux partagés** : Relations via les définitions de réseaux
- **Volumes partagés** : Relations via les montages de volumes

## Exemple Dockerfile

```dockerfile
# Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

Archiviz détectera :
- L'image de base `python:3.9-slim`
- Les instructions RUN et COPY
- La commande CMD

## Exemple Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    depends_on:
      - db
    networks:
      - app-network
  
  db:
    image: postgres:13
    volumes:
      - db-data:/var/lib/postgresql/data
    networks:
      - app-network

networks:
  app-network:

volumes:
  db-data:
```

Archiviz détectera :
- Les services `web` et `db`
- La relation de dépendance (`depends_on`) de web vers db
- Le réseau partagé `app-network`
- Le volume `db-data`

## Patterns architecturaux détectés

### Microservices
- Services indépendants
- Communication via réseaux
- Isolation des données

### Architecture multi-conteneurs
- Application web
- Base de données
- Cache (Redis)
- Message queue (RabbitMQ)

## Limitations

- Les scripts d'entrée (entrypoint scripts) ne sont pas analysés
- Les variables d'environnement ne sont pas analysées en détail
- Les fichiers de configuration Docker complexes sont partiellement analysés
- Les orchestrateurs (Kubernetes, Swarm) ne sont pas supportés

## Bonnes pratiques pour une meilleure analyse

1. **Utiliser des images officielles** : Meilleure traçabilité
2. **Documenter les services** : Les commentaires sont préservés
3. **Organiser en fichiers logiques** : Un docker-compose par environnement
4. **Utiliser des réseaux nommés** : Meilleure visibilité des communications
