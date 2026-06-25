"""
Gestionnaire principal de l'analyse multi-langages.
"""

from typing import List, Set, Optional
from pathlib import Path
import pathspec

from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.analyseur.adaptateur_base import AdaptateurBase
from archiviz.analyseur.adaptateur_python import AdaptateurPython
from archiviz.analyseur.adaptateur_javascript import AdaptateurJavaScript
from archiviz.analyseur.adaptateur_java import AdaptateurJava
from archiviz.analyseur.adaptateur_go import AdaptateurGo
from archiviz.analyseur.adaptateur_rust import AdaptateurRust
from archiviz.analyseur.adaptateur_csharp import AdaptateurCSharp
from archiviz.analyseur.adaptateur_sql import AdaptateurSQL
from archiviz.analyseur.adaptateur_docker import AdaptateurDocker


class GestionnaireAnalyse:
    """Gestionnaire principal de l'analyse multi-langages."""
    
    def __init__(self, modele_graphe: ModeleGraphe):
        """Initialise le gestionnaire d'analyse."""
        self.modele_graphe = modele_graphe
        self.adaptateurs: List[AdaptateurBase] = []
        self._initialiser_adaptateurs()
        self.patterns_ignore: Set[str] = self._patterns_ignore_par_defaut()
    
    def _initialiser_adaptateurs(self) -> None:
        """Initialise tous les adaptateurs disponibles."""
        self.adaptateurs = [
            AdaptateurPython(self.modele_graphe),
            AdaptateurJavaScript(self.modele_graphe),
            AdaptateurJava(self.modele_graphe),
            AdaptateurGo(self.modele_graphe),
            AdaptateurRust(self.modele_graphe),
            AdaptateurCSharp(self.modele_graphe),
            AdaptateurSQL(self.modele_graphe),
            AdaptateurDocker(self.modele_graphe)
        ]
    
    def _patterns_ignore_par_defaut(self) -> Set[str]:
        """Retourne les patterns de fichiers à ignorer par défaut."""
        return {
            ".git",
            ".gitignore",
            ".gitattributes",
            "__pycache__",
            "*.pyc",
            "*.pyo",
            "*.pyd",
            ".DS_Store",
            "Thumbs.db",
            "*.egg-info",
            ".pytest_cache",
            ".mypy_cache",
            ".tox",
            ".venv",
            "venv",
            "env",
            ".env",
            "node_modules",
            ".next",
            ".nuxt",
            "dist",
            "build",
            "target",
            "bin",
            "obj",
            "*.log",
            "*.tmp",
            "*.swp",
            "*.swo",
            "*~"
        }
    
    def definir_patterns_ignore(self, patterns: List[str]) -> None:
        """Définit les patterns de fichiers à ignorer."""
        self.patterns_ignore.update(patterns)
    
    def _doit_ignorer(self, chemin: str) -> bool:
        """Vérifie si un chemin doit être ignoré."""
        chemin_path = Path(chemin)
        
        # Vérifier les patterns de fichiers
        for pattern in self.patterns_ignore:
            if chemin_path.match(pattern):
                return True
        
        # Vérifier le .gitignore si présent
        gitignore_path = Path(chemin).parent / ".gitignore"
        if gitignore_path.exists():
            try:
                with open(gitignore_path, "r", encoding="utf-8") as f:
                    spec = pathspec.PathSpec.from_lines("gitwildmatch", f)
                    chemin_rel = Path(chemin).relative_to(gitignore_path.parent)
                    if spec.match_file(str(chemin_rel)):
                        return True
            except Exception:
                pass
        
        return False
    
    def trouver_adaptateur(self, chemin_fichier: str) -> Optional[AdaptateurBase]:
        """Trouve l'adaptateur approprié pour un fichier."""
        for adaptateur in self.adaptateurs:
            if adaptateur.peut_analyser(chemin_fichier):
                return adaptateur
        return None
    
    def analyser_repertoire(self, chemin_repertoire: str) -> None:
        """Analyse récursivement un répertoire."""
        chemin = Path(chemin_repertoire)
        
        if not chemin.exists() or not chemin.is_dir():
            raise ValueError(f"Le répertoire {chemin_repertoire} n'existe pas")
        
        for racine, dossiers, fichiers in chemin.walk():
            for fichier in fichiers:
                chemin_fichier = racine / fichier
                
                if self._doit_ignorer(str(chemin_fichier)):
                    continue
                
                adaptateur = self.trouver_adaptateur(str(chemin_fichier))
                if adaptateur:
                    adaptateur.analyser_fichier(str(chemin_fichier))
    
    def analyser_fichier(self, chemin_fichier: str) -> None:
        """Analyse un fichier spécifique."""
        if self._doit_ignorer(chemin_fichier):
            return
        
        adaptateur = self.trouver_adaptateur(chemin_fichier)
        if adaptateur:
            adaptateur.analyser_fichier(chemin_fichier)
    
    def reanalyser_fichier(self, chemin_fichier: str) -> None:
        """Réanalyse un fichier (supprime d'abord les anciens nœuds)."""
        # Supprimer les anciens nœuds associés à ce fichier
        noeuds_existants = self.modele_graphe.obtenir_noeuds_par_chemin(chemin_fichier)
        for noeud in noeuds_existants:
            self.modele_graphe.supprimer_noeud(noeud.identifiant)
        
        # Réanalyser le fichier
        self.analyser_fichier(chemin_fichier)
    
    def obtenir_statistiques(self) -> dict:
        """Retourne les statistiques de l'analyse."""
        stats = {
            "nombre_noeuds": len(self.modele_graphe.noeuds),
            "nombre_aretes": len(self.modele_graphe.aretes),
            "langages_detectes": set(),
            "types_noeuds": {}
        }
        
        for noeud in self.modele_graphe.noeuds.values():
            if noeud.langage:
                stats["langages_detectes"].add(noeud.langage)
            
            type_noeud = noeud.type_noeud.value
            stats["types_noeuds"][type_noeud] = stats["types_noeuds"].get(type_noeud, 0) + 1
        
        stats["langages_detectes"] = list(stats["langages_detectes"])
        return stats
