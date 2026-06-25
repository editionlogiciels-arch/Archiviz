# Analyse Java avec Archiviz

Archiviz analyse les projets Java en extrayant les classes, interfaces, méthodes et leurs relations.

## Composants détectés

### Fichiers
- `.java` - Fichiers source Java

### Packages
- Déclarations de package (`package com.example.project;`)
- Imports de packages (`import java.util.List;`)
- Imports statiques (`import static java.util.Collections.*;`)

### Classes
- Classes standards (`public class MaClasse {}`)
- Classes abstraites (`public abstract class ClasseAbstraite {}`)
- Classes internes
- Classes avec héritage (`class SousClasse extends Parent {}`)

### Interfaces
- Définitions d'interface (`public interface MonInterface {}`)
- Implémentations multiples (`class Classe implements Interface1, Interface2 {}`)
- Interfaces fonctionnelles

### Méthodes
- Méthodes d'instance
- Méthodes statiques
- Méthodes abstraites
- Constructeurs
- Surcharge de méthodes

## Relations détectées

- **Imports** : Relations entre packages et classes importées
- **Héritage** : Relations entre classes parentes et enfants
- **Implémentation** : Relations entre interfaces et classes qui les implémentent
- **Appels de méthodes** : Relations entre méthodes appelantes et appelées
- **Utilisation de types** : Relations via les types de paramètres et retours

## Exemple

```java
// fichier: com/example/service/UserService.java
package com.example.service;

import com.example.model.User;
import com.example.repository.UserRepository;
import java.util.List;

public class UserService {
    private final UserRepository repository;
    
    public UserService(UserRepository repository) {
        this.repository = repository;
    }
    
    public List<User> getAllUsers() {
        return repository.findAll();
    }
    
    public User createUser(String name) {
        User user = new User(name);
        return repository.save(user);
    }
}
```

Archiviz détectera :
- Le package `com.example.service`
- Les imports vers `User`, `UserRepository`, `List`
- La classe `UserService` avec ses méthodes
- Les relations entre ces composants

## Patterns architecturaux détectés

### MVC (Model-View-Controller)
- Controllers (classes dans packages `controller`, `web`)
- Models (classes dans packages `model`, `entity`, `domain`)
- Views (templates, JSP, Thymeleaf)

### Spring Boot
- Controllers (`@RestController`, `@Controller`)
- Services (`@Service`)
- Repositories (`@Repository`)
- Components (`@Component`)

### Architecture en couches
- Présentation (controllers, handlers)
- Application (services, use cases)
- Domaine (entities, models)
- Infrastructure (repositories, config)

## Limitations

- Les annotations complexes ne sont pas analysées en détail
- Le code généré (Lombok, MapStruct) est partiellement analysé
- Les réflexions dynamiques ne sont pas analysées
- Les fichiers de configuration (pom.xml, build.gradle) ne sont pas analysés

## Bonnes pratiques pour une meilleure analyse

1. **Organiser en packages logiques** : Facilite la détection des couches
2. **Utiliser des imports explicites** : Éviter les imports avec `*`
3. **Préférer l'injection de dépendances** : Meilleure visibilité des relations
4. **Documenter les classes** : Les Javadoc sont préservés dans les métadonnées
