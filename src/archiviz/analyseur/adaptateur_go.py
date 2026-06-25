"""
Adaptateur pour l'analyse de code Go.
"""

import re
from typing import Dict, List, Tuple

from archiviz.analyseur.adaptateur_base import AdaptateurBase
from archiviz.graphe.modele_graphe import ModeleGraphe


class AdaptateurGo(AdaptateurBase):
    """Adaptateur pour l'analyse de code Go."""
    
    def __init__(self, modele_graphe: ModeleGraphe):
        """Initialise l'adaptateur Go."""
        super().__init__(modele_graphe)
        self.extensions_fichiers = {".go"}
        self.langage = "go"
    
    def analyser_fichier(self, chemin_fichier: str) -> None:
        """Analyse un fichier Go et met à jour le graphe."""
        try:
            with open(chemin_fichier, "r", encoding="utf-8") as f:
                contenu = f.read()
            
            noeud_fichier = self.creer_noeud_fichier(chemin_fichier)
            self.modele_graphe.ajouter_noeud(noeud_fichier)
            
            imports = self.extraire_imports(contenu)
            for import_nom, ligne in imports:
                noeud_module = self.creer_noeud_module(import_nom, chemin_fichier)
                self.modele_graphe.ajouter_noeud(noeud_module)
                arete = self.creer_arete_import(noeud_fichier.identifiant, noeud_module.identifiant)
                self.modele_graphe.ajouter_arete(arete)
            
            fonctions = self.extraire_fonctions(contenu)
            for fonction_info in fonctions:
                noeud_fonction = self.creer_noeud_fonction(
                    fonction_info["nom"],
                    chemin_fichier,
                    (fonction_info["ligne_debut"], fonction_info["ligne_fin"])
                )
                self.modele_graphe.ajouter_noeud(noeud_fonction)
                arete = self.creer_arete_import(noeud_fichier.identifiant, noeud_fonction.identifiant)
                self.modele_graphe.ajouter_arete(arete)
            
        except Exception:
            pass
    
    def extraire_imports(self, contenu: str) -> List[Tuple[str, int]]:
        """Extrait les imports du contenu Go."""
        imports = []
        lignes = contenu.split("\n")
        
        pattern_import = r"import\s+\"([^\"]+)\""
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_import, ligne)
            for correspondance in correspondances:
                imports.append((correspondance, i))
        
        return imports
    
    def extraire_classes(self, contenu: str) -> List[Dict]:
        """Extrait les structures (classes) du contenu Go."""
        classes = []
        lignes = contenu.split("\n")
        
        pattern_struct = r"type\s+(\w+)\s+struct"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_struct, ligne)
            for correspondance in correspondances:
                classes.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        return classes
    
    def extraire_fonctions(self, contenu: str) -> List[Dict]:
        """Extrait les fonctions du contenu Go."""
        fonctions = []
        lignes = contenu.split("\n")
        
        pattern_fonction = r"func\s+(?:\(\s*\w+\s+\*?\w+\s*\)\s+)?(\w+)\s*\("
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_fonction, ligne)
            for correspondance in correspondances:
                fonctions.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        return fonctions
