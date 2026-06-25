# Changelog

Tous les changements notables dans ce projet seront documentés dans ce fichier.

## [0.1.1] - 2026-06-25

### Modifié
- Licence changée de Proprietary vers MIT (open source)
- Interface web : passage en thème clair, corrections d'affichage des modules

## [0.1.0] - 2026-06-24

### Ajouté
- Système d'analyse multi-langages (Python, JavaScript, Java, Go, Rust, C#, SQL, Docker)
- Modèle de graphe unifié avec nœuds et arêtes
- Surveillance du système de fichiers avec watchdog
- Serveur web FastAPI avec WebSocket pour les mises à jour en temps réel
- Interface web interactive avec visualisation de graphe (vis.js)
- Assistance IA pour la réduction du bruit et la détection de motifs
- CLI `archiviz start` pour lancer l'analyse et le serveur
- Détection automatique des couches architecturales
- Détection des dépendances cycliques
- Détection des points de fragilité
- Filtres par type de nœud, langage et recherche
- Documentation complète
- Tests unitaires

### Fonctionnalités
- Analyse incrémentale avec surveillance en temps réel
- Visualisation interactive du graphe d'architecture
- Détection de motifs architecturaux (MVC, Microservices, Hexagonal, Couches)
- Explications en langage naturel des relations entre composants
- Masquage des dépendances standard et du code généré
- Fonctionnement 100% local sans dépendance cloud obligatoire
