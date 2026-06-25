"""
Adaptateur pour l'analyse de fichiers Docker.
"""

import re
from typing import Dict, List, Tuple

from archiviz.analyseur.adaptateur_base import AdaptateurBase
from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.graphe.noeud import Noeud, TypeNoeud


class AdaptateurDocker(AdaptateurBase):
    """Adaptateur pour l'analyse de fichiers Docker."""
    
    def __init__(self, modele_graphe: ModeleGraphe):
        """Initialise l'adaptateur Docker."""
        super().__init__(modele_graphe)
        self.extensions_fichiers = {".dockerfile", "Dockerfile"}
        self.langage = "docker"
    
    def analyser_fichier(self, chemin_fichier: str) -> None:
        """Analyse un fichier Docker et met à jour le graphe."""
        try:
            with open(chemin_fichier, "r", encoding="utf-8") as f:
                contenu = f.read()
            
            noeud_fichier = self.creer_noeud_fichier(chemin_fichier)
            self.modele_graphe.ajouter_noeud(noeud_fichier)
            
            conteneurs = self.extraire_conteneurs(contenu)
            for conteneur_info in conteneurs:
                identifiant = self.modele_graphe.generer_identifiant_noeud(
                    chemin_fichier, conteneur_info["nom"], TypeNoeud.CONTENEUR
                )
                noeud_conteneur = Noeud(
                    identifiant=identifiant,
                    type_noeud=TypeNoeud.CONTENEUR,
                    nom=conteneur_info["nom"],
                    chemin=chemin_fichier,
                    langage=self.langage,
                    lignes_debut=conteneur_info["ligne_debut"],
                    lignes_fin=conteneur_info["ligne_fin"]
                )
                self.modele_graphe.ajouter_noeud(noeud_conteneur)
            
        except Exception:
            pass
    
    def extraire_imports(self, contenu: str) -> List[Tuple[str, int]]:
        """Extrait les imports du contenu Docker."""
        imports = []
        lignes = contenu.split("\n")
        
        pattern_from = r"FROM\s+(\S+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_from, ligne, re.IGNORECASE)
            for correspondance in correspondances:
                imports.append((correspondance, i))
        
        return imports
    
    def extraire_classes(self, contenu: str) -> List[Dict]:
        """Extrait les classes du contenu Docker (non applicable)."""
        return []
    
    def extraire_fonctions(self, contenu: str) -> List[Dict]:
        """Extrait les fonctions du contenu Docker."""
        fonctions = []
        lignes = contenu.split("\n")
        
        pattern_run = r"RUN\s+(.+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_run, ligne, re.IGNORECASE)
            for correspondance in correspondances:
                fonctions.append({
                    "nom": correspondance[:50],
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        return fonctions
    
    def extraire_conteneurs(self, contenu: str) -> List[Dict]:
        """Extrait les informations de conteneur du contenu Docker."""
        conteneurs = []
        lignes = contenu.split("\n")
        
        # Extraire le nom de l'image de base
        pattern_from = r"FROM\s+(\S+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_from, ligne, re.IGNORECASE)
            for correspondance in correspondances:
                conteneurs.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        return conteneurs
