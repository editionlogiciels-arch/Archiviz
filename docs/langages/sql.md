# Analyse SQL avec Archiviz

Archiviz analyse les fichiers SQL en extrayant les tables, vues, procédures stockées et leurs relations.

## Composants détectés

### Fichiers
- `.sql` - Fichiers SQL

### Tables
- Définitions de tables (`CREATE TABLE nom_table`)
- Tables avec colonnes et types
- Contraintes (PRIMARY KEY, FOREIGN KEY)
- Index

### Vues
- Définitions de vues (`CREATE VIEW nom_vue AS`)
- Vues basées sur des tables

### Procédures stockées
- Procédures (`CREATE PROCEDURE nom_procedure`)
- Fonctions (`CREATE FUNCTION nom_fonction`)
- Triggers

## Relations détectées

- **Dépendances de tables** : Relations via FOREIGN KEY
- **Utilisation dans les vues** : Tables utilisées dans les définitions de vues
- **Appels de procédures** : Relations entre procédures qui s'appellent

## Exemple

```sql
-- Création de la table users
CREATE TABLE users (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE
);

-- Création de la table orders avec clé étrangère
CREATE TABLE orders (
    id INT PRIMARY KEY,
    user_id INT,
    total DECIMAL(10, 2),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Procédure stockée
CREATE PROCEDURE GetUserOrders(user_id INT)
BEGIN
    SELECT * FROM orders WHERE user_id = user_id;
END;
```

Archiviz détectera :
- Les tables `users` et `orders`
- La relation FOREIGN KEY entre `orders.user_id` et `users.id`
- La procédure stockée `GetUserOrders`
- La relation entre la procédure et la table `orders`

## Dialectes supportés

Archiviz supporte les dialectes SQL suivants :
- PostgreSQL
- MySQL / MariaDB
- SQLite
- SQL Server
- Oracle

## Patterns architecturaux détectés

### Schéma relationnel
- Tables principales
- Tables de liaison (many-to-many)
- Tables de référence

### Normalisation
- Détection des redondances potentielles
- Identification des tables sans relations

## Limitations

- Les requêtes complexes (JOIN, subqueries) ne sont pas analysées en détail
- Les fonctions d'agrégation ne sont pas analysées
- Les fichiers de migration (Flyway, Liquibase) sont analysés comme du SQL standard
- Les schémas dynamiques ne sont pas détectés

## Bonnes pratiques pour une meilleure analyse

1. **Utiliser des contraintes explicites** : Facilite la détection des relations
2. **Nommer les contraintes** : Meilleure lisibilité
3. **Documenter les tables** : Les commentaires sont préservés
4. **Organiser en fichiers logiques** : Un fichier par table ou par fonctionnalité
