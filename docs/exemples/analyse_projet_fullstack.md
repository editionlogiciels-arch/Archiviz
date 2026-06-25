# Exemple : Analyse d'un projet Fullstack

Cet exemple montre comment analyser un projet fullstack avec frontend JavaScript et backend Python.

## Structure du projet

```
mon_projet_fullstack/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── models/
│   │   │   └── user.py
│   │   ├── services/
│   │   │   └── user_service.py
│   │   └── repositories/
│   │       └── user_repository.py
│   ├── requirements.txt
│   └── README.md
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── UserList.jsx
│   │   │   └── UserForm.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── index.js
│   ├── package.json
│   └── README.md
└── docker-compose.yml
```

## Lancer l'analyse

```bash
# Naviguer vers le répertoire racine du projet
cd mon_projet_fullstack

# Lancer Archiviz
archiviz start
```

Archiviz analysera automatiquement :
- Les fichiers Python du backend
- Les fichiers JavaScript/React du frontend
- Le fichier Docker Compose
- Les relations entre les composants

## Résultats attendus

### Statistiques
- **Composants** : ~30 (fichiers, modules, classes, fonctions, composants React)
- **Relations** : ~40 (imports, appels, dépendances)
- **Langages** : Python, JavaScript, Docker

### Couches détectées
- **Présentation** : Composants React (`UserList.jsx`, `UserForm.jsx`)
- **Application** : Services backend (`user_service.py`), API frontend (`api.js`)
- **Domaine** : Models backend (`user.py`)
- **Persistance** : Repositories backend (`user_repository.py`)
- **Infrastructure** : Docker Compose

### Relations détectées
- Frontend → Backend via API HTTP
- Backend → Base de données via repositories
- Composants React entre eux
- Services backend entre eux

## Exemple de code analysé

### Backend Python

```python
# backend/app/main.py
from fastapi import FastAPI
from app.services.user_service import UserService
from app.repositories.user_repository import UserRepository

app = FastAPI()

@app.get("/api/users")
def get_users():
    repository =UserRepository()
    service = UserService(repository)
    return service.get_all_users()
```

### Frontend JavaScript

```javascript
// frontend/src/services/api.js
const API_BASE_URL = 'http://localhost:8000/api';

export async function getUsers() {
  const response = await fetch(`${API_BASE_URL}/users`);
  return response.json();
}

// frontend/src/components/UserList.jsx
import React, { useEffect, useState } from 'react';
import { getUsers } from '../services/api';

function UserList() {
  const [users, setUsers] = useState([]);
  
  useEffect(() => {
    getUsers().then(setUsers);
  }, []);
  
  return (
    <div>
      <h1>Utilisateurs</h1>
      <ul>
        {users.map(user => (
          <li key={user.id}>{user.name}</li>
        ))}
      </ul>
    </div>
  );
}

export default UserList;
```

### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    depends_on:
      - db
  
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend
  
  db:
    image: postgres:13
    environment:
      POSTGRES_DB: mydb
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
```

## Visualisation

Dans l'interface web, vous verrez :
- Deux clusters principaux : backend et frontend
- Des connexions entre le frontend et le backend (API)
- Les conteneurs Docker et leurs dépendances
- Une coloration par langage (Python en bleu, JavaScript en jaune, Docker en cyan)

## Avec assistance IA

```bash
archiviz start --ia
```

L'IA détectera :
- L'architecture microservices (backend, frontend, db)
- Les appels HTTP entre frontend et backend
- Les dépendances de conteneurs Docker
- Les éventuels cycles de dépendances
