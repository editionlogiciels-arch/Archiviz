"""
Surveillance du système de fichiers avec watchdog.
"""

import asyncio
from typing import Callable, Optional
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileSystemEvent

from archiviz.analyseur.gestionnaire_analyse import GestionnaireAnalyse


class GestionnaireEvenementsFichiers(FileSystemEventHandler):
    """Gestionnaire d'événements de fichiers pour watchdog."""
    
    def __init__(self, gestionnaire_analyse: GestionnaireAnalyse, 
                 rappel_modification: Optional[Callable] = None):
        """Initialise le gestionnaire d'événements."""
        super().__init__()
        self.gestionnaire_analyse = gestionnaire_analyse
        self.rappel_modification = rappel_modification
        self._file_en_attente = set()
    
    def on_created(self, evenement: FileSystemEvent) -> None:
        """Gère la création d'un fichier."""
        if evenement.is_directory:
            return
        
        try:
            self.gestionnaire_analyse.analyser_fichier(evenement.src_path)
            if self.rappel_modification:
                self.rappel_modification("created", evenement.src_path)
        except Exception:
            pass
    
    def on_modified(self, evenement: FileSystemEvent) -> None:
        """Gère la modification d'un fichier."""
        if evenement.is_directory:
            return
        
        # Éviter les traitements multiples pour le même fichier
        if evenement.src_path in self._file_en_attente:
            return
        
        self._file_en_attente.add(evenement.src_path)
        
        try:
            self.gestionnaire_analyse.reanalyser_fichier(evenement.src_path)
            if self.rappel_modification:
                self.rappel_modification("modified", evenement.src_path)
        except Exception:
            pass
        finally:
            self._file_en_attente.discard(evenement.src_path)
    
    def on_deleted(self, evenement: FileSystemEvent) -> None:
        """Gère la suppression d'un fichier."""
        if evenement.is_directory:
            return
        
        try:
            noeuds = self.gestionnaire_analyse.modele_graphe.obtenir_noeuds_par_chemin(evenement.src_path)
            for noeud in noeuds:
                self.gestionnaire_analyse.modele_graphe.supprimer_noeud(noeud.identifiant)
            
            if self.rappel_modification:
                self.rappel_modification("deleted", evenement.src_path)
        except Exception:
            pass
    
    def on_moved(self, evenement: FileSystemEvent) -> None:
        """Gère le déplacement d'un fichier."""
        if evenement.is_directory:
            return
        
        try:
            # Supprimer les anciens nœuds
            noeuds = self.gestionnaire_analyse.modele_graphe.obtenir_noeuds_par_chemin(evenement.src_path)
            for noeud in noeuds:
                self.gestionnaire_analyse.modele_graphe.supprimer_noeud(noeud.identifiant)
            
            # Analyser le nouveau chemin
            if hasattr(evenement, 'dest_path'):
                self.gestionnaire_analyse.analyser_fichier(evenement.dest_path)
            
            if self.rappel_modification:
                self.rappel_modification("moved", evenement.src_path)
        except Exception:
            pass


class ObservateurFichiers:
    """Observateur de fichiers pour la surveillance en temps réel."""
    
    def __init__(self, gestionnaire_analyse: GestionnaireAnalyse,
                 rappel_modification: Optional[Callable] = None):
        """Initialise l'observateur de fichiers."""
        self.gestionnaire_analyse = gestionnaire_analyse
        self.rappel_modification = rappel_modification
        self.observer: Optional[Observer] = None
        self._chemin_surveille: Optional[str] = None
        self._actif: bool = False
    
    def demarrer(self, chemin_repertoire: str) -> None:
        """Démarre la surveillance du répertoire."""
        if self._actif:
            return
        
        chemin = Path(chemin_repertoire)
        if not chemin.exists() or not chemin.is_dir():
            raise ValueError(f"Le répertoire {chemin_repertoire} n'existe pas")
        
        self._chemin_surveille = str(chemin)
        self.observer = Observer()
        gestionnaire_evenements = GestionnaireEvenementsFichiers(
            self.gestionnaire_analyse,
            self.rappel_modification
        )
        
        self.observer.schedule(gestionnaire_evenements, self._chemin_surveille, recursive=True)
        self.observer.start()
        self._actif = True
    
    def arreter(self) -> None:
        """Arrête la surveillance."""
        if not self._actif or not self.observer:
            return
        
        self.observer.stop()
        self.observer.join()
        self.observer = None
        self._actif = False
        self._chemin_surveille = None
    
    def est_actif(self) -> bool:
        """Vérifie si la surveillance est active."""
        return self._actif
    
    def obtenir_chemin_surveille(self) -> Optional[str]:
        """Retourne le chemin actuellement surveillé."""
        return self._chemin_surveille
