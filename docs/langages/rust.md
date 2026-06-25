# Analyse Rust avec Archiviz

Archiviz analyse les projets Rust en extrayant les modules, structures, fonctions et leurs relations.

## Composants détectés

### Fichiers
- `.rs` - Fichiers source Rust

### Modules
- Déclarations de module (`mod mon_module;`)
- Modules inline (`mod mon_module { ... }`)
- Imports (`use std::collections::HashMap;`)
- Imports avec alias (`use std::io as stdio;`)

### Structures
- Définitions de struct (`struct User {}`)
- Structs avec champs nommés
- Structs tuple-like
- Structs unit-like
- Enums (`enum MonEnum {}`)

### Fonctions
- Fonctions standards (`fn ma_fonction() {}`)
- Méthodes de structures (`impl User { fn nom(&self) {} }`)
- Fonctions associées (`fn new() -> Self`)
- Fonctions asynchrones (`async fn async_fonction() {}`)
- Fonctions génériques

### Traits
- Définitions de trait (`trait MonTrait {}`)
- Implémentations de traits (`impl MonTrait pour MaStruct {}`)

## Relations détectées

- **Imports** : Relations entre modules et items importés
- **Composition** : Relations via les champs de structs
- **Traits** : Relations entre traits et implémentations
- **Appels de fonctions** : Relations entre fonctions appelantes et appelées

## Exemple

```rust
// fichier: services/user_service.rs
use crate::models::User;
use crate::repositories::UserRepository;

pub struct UserService {
    repository: UserRepository,
}

impl UserService {
    pub fn new(repository: UserRepository) -> Self {
        Self { repository }
    }
    
    pub fn get_all_users(&self) -> Vec<User> {
        self.repository.find_all()
    }
    
    pub fn create_user(&self, name: String) -> User {
        let user = User { name };
        self.repository.save(user)
    }
}
```

Archiviz détectera :
- Le module `services`
- Les imports vers `User`, `UserRepository`
- La structure `UserService` avec ses méthodes
- Les relations entre ces composants

## Patterns architecturaux détectés

### Architecture en couches
- Domain (entities)
- Application (services)
- Infrastructure (repositories)

### Actor Model
- Actors (structs avec implémentation)
- Messages (enums)
- Communication

## Limitations

- Les macros complexes ne sont pas analysées en détail
- Les lifetimes sont analysés comme des annotations
- Le code unsafe est analysé comme du code standard
- Les fichiers de configuration (`Cargo.toml`) ne sont pas analysés

## Bonnes pratiques pour une meilleure analyse

1. **Organiser en modules logiques** : Facilite la navigation
2. **Utiliser des traits** : Meilleure abstraction
3. **Éviter les imports cycliques** : Archiviz les détectera
4. **Documenter les items** : Les doc comments sont préservés
