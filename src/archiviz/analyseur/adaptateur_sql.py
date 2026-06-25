"""
Adaptateur pour l'analyse de code SQL.
"""

import re
from typing import Dict, List, Tuple

from archiviz.analyseur.adaptateur_base import AdaptateurBase
from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.graphe.noeud import Noeud, TypeNoeud


class AdaptateurSQL(AdaptateurBase):
    """Adaptateur pour l'analyse de code SQL."""
    
    def __init__(self, modele_graphe: ModeleGraphe):
        """Initialise l'adaptateur SQL."""
        super().__init__(modele_graphe)
        self.extensions_fichiers = {".sql"}
        self.langage = "sql"
    
    def analyser_fichier(self, chemin_fichier: str) -> None:
        """Analyse un fichier SQL et met à jour le graphe."""
        try:
            with open(chemin_fichier, "r", encoding="utf-8") as f:
                contenu = f.read()
            
            noeud_fichier = self.creer_noeud_fichier(chemin_fichier)
            self.modele_graphe.ajouter_noeud(noeud_fichier)
            
            tables = self.extraire_tables(contenu)
            for table_info in tables:
                identifiant = self.modele_graphe.generer_identifiant_noeud(
                    chemin_fichier, table_info["nom"], TypeNoeud.TABLE_BASE_DONNEES
                )
                noeud_table = Noeud(
                    identifiant=identifiant,
                    type_noeud=TypeNoeud.TABLE_BASE_DONNEES,
                    nom=table_info["nom"],
                    chemin=chemin_fichier,
                    langage=self.langage,
                    lignes_debut=table_info["ligne_debut"],
                    lignes_fin=table_info["ligne_fin"]
                )
                self.modele_graphe.ajouter_noeud(noeud_table)
            
        except Exception:
            pass
    
    def extraire_imports(self, contenu: str) -> List[Tuple[str, int]]:
        """Extrait les imports du contenu SQL (non applicable)."""
        return []
    
    def extraire_classes(self, contenu: str) -> List[Dict]:
        """Extrait les classes du contenu SQL (non applicable)."""
        return []
    
    def extraire_fonctions(self, contenu: str) -> List[Dict]:
        """Extrait les fonctions du contenu SQL."""
        fonctions = []
        lignes = contenu.split("\n")
        
        pattern_procedure = r"CREATE\s+(?:OR\s+REPLACE\s+)?PROCEDURE\s+(\w+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_procedure, ligne, re.IGNORECASE)
            for correspondance in correspondances:
                fonctions.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        pattern_fonction = r"CREATE\s+(?:OR\s+REPLACE\s+)?FUNCTION\s+(\w+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_fonction, ligne, re.IGNORECASE)
            for correspondance in correspondances:
                fonctions.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        return fonctions
    
    def extraire_tables(self, contenu: str) -> List[Dict]:
        """Extrait les tables du contenu SQL."""
        tables = []
        lignes = contenu.split("\n")
        
        pattern_table = r"CREATE\s+(?:OR\s+REPLACE\s+)?TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?(?:[\w.]+\.)?(\w+)"
        for i, ligne in enumerate(lignes, 1):
            correspondances = re.findall(pattern_table, ligne, re.IGNORECASE)
            for correspondance in correspondances:
                tables.append({
                    "nom": correspondance,
                    "ligne_debut": i,
                    "ligne_fin": i
                })
        
        return tables
