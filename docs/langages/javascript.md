# Analyse JavaScript/TypeScript avec Archiviz

Archiviz analyse les projets JavaScript et TypeScript en extrayant les imports, classes, fonctions et leurs relations.

## Composants détectés

### Fichiers
- `.js` - JavaScript standard
- `.jsx` - React JSX
- `.ts` - TypeScript
- `.tsx` - React TypeScript
- `.mjs` - ES Modules
- `.cjs` - CommonJS

### Modules
- Imports ES6 (`import { func } from 'module'`)
- Imports par défaut (`import Module from 'module'`)
- Imports dynamiques (`import('module')`)
- Require CommonJS (`const module = require('module')`)

### Classes
- Classes ES6 (`class MaClasse {}`)
- Classes avec héritage (`class SousClasse extends Parent {}`)
- Méthodes de classe et d'instance
- Propriétés de classe

### Fonctions
- Fonctions nommées (`function maFonction() {}`)
- Fonctions fléchées (`const maFonction = () => {}`)
- Méthodes d'objets
- Fonctions asynchrones (`async function() {}`)

## Relations détectées

- **Imports** : Relations entre modules importés
- **Héritage** : Relations entre classes parentes et enfants
- **Appels de fonctions** : Relations entre fonctions appelantes et appelées
- **Utilisation de composants** : Pour React et frameworks similaires

## Exemple JavaScript

```javascript
// fichier: services/userService.js
import { User } from '../models/user.js';
import { UserRepository } from '../repositories/userRepository.js';

class UserService {
  constructor(repository) {
    this.repository = repository;
  }
  
  async getAllUsers() {
    return await this.repository.findAll();
  }
  
  createUser(name) {
    const user = new User(name);
    return this.repository.save(user);
  }
}

export default UserService;
```

## Exemple TypeScript

```typescript
// fichier: services/UserService.ts
import { User } from '../models/User';
import { UserRepository } from '../repositories/UserRepository';

interface UserServiceOptions {
  repository: UserRepository;
}

class UserService {
  private repository: UserRepository;
  
  constructor(options: UserServiceOptions) {
    this.repository = options.repository;
  }
  
  async getAllUsers(): Promise<User[]> {
    return await this.repository.findAll();
  }
  
  createUser(name: string): User {
    const user = new User(name);
    return this.repository.save(user);
  }
}

export default UserService;
```

## Frameworks supportés

### React
- Composants fonctionnels
- Composants de classe
- Hooks personnalisés
- Relations entre composants

### Node.js
- Modules CommonJS et ES6
- Dépendances npm
- Structure de dossiers typique

### Vue.js
- Composants SFC
- Composition API
- Options API

## Limitations

- Le code minifié n'est pas analysé efficacement
- Les générateurs de code (babel, webpack) ne sont pas analysés
- Les imports dynamiques complexes sont limités
- Le code dans les templates (Vue, Angular) est partiellement analysé

## Bonnes pratiques pour une meilleure analyse

1. **Utiliser des imports explicites** : Préférez les imports nommés
2. **Éviter les imports dynamiques** : Sauf si nécessaire pour le lazy loading
3. **Structurer en modules** : Facilite la visualisation de l'architecture
4. **Utiliser TypeScript** : Meilleure analyse des types et interfaces
