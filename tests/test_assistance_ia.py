"""
Tests pour l'assistance IA.
"""

import pytest

from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.graphe.noeud import Noeud, TypeNoeud
from archiviz.graphe.arete import Arete, TypeArete
from archiviz.assistance_ia.analyseur_ia import AnalyseurIA


def test_creation_analyseur_ia():
    """Teste la création de l'analyseur IA."""
    modele = ModeleGraphe()
    analyseur = AnalyseurIA(modele)
    assert analyseur is not None


def test_reduction_bruit():
    """Teste la réduction du bruit."""
    modele = ModeleGraphe()
    analyseur = AnalyseurIA(modele)
    
    # Ajouter un nœud de module standard
    noeud = Noeud(
        identifiant="os",
        type_noeud=TypeNoeud.MODULE,
        nom="os",
        chemin="",
        langage="python"
    )
    modele.ajouter_noeud(noeud)
    
    assert noeud.visible == True
    
    analyseur.reduire_bruit()
    
    assert noeud.visible == False


def test_detection_couches():
    """Teste la détection des couches architecturales."""
    modele = ModeleGraphe()
    analyseur = AnalyseurIA(modele)
    
    # Ajouter des nœuds dans différentes couches
    noeud_controller = Noeud(
        identifiant="controller",
        type_noeud=TypeNoeud.CLASSE,
        nom="UserController",
        chemin="/controllers",
        langage="python"
    )
    
    noeud_service = Noeud(
        identifiant="service",
        type_noeud=TypeNoeud.SERVICE,
        nom="UserService",
        chemin="/services",
        langage="python"
    )
    
    modele.ajouter_noeud(noeud_controller)
    modele.ajouter_noeud(noeud_service)
    
    couches = analyseur.detecter_couches_architecture()
    
    assert len(couches) > 0


def test_detection_dependances_cycliques():
    """Teste la détection des dépendances cycliques."""
    modele = ModeleGraphe()
    analyseur = AnalyseurIA(modele)
    
    # Créer un cycle
    noeud1 = Noeud(
        identifiant="noeud1",
        type_noeud=TypeNoeud.FICHIER,
        nom="test1.py",
        chemin="/chemin"
    )
    noeud2 = Noeud(
        identifiant="noeud2",
        type_noeud=TypeNoeud.FICHIER,
        nom="test2.py",
        chemin="/chemin"
    )
    
    modele.ajouter_noeud(noeud1)
    modele.ajouter_noeud(noeud2)
    
    arete1 = Arete(
        identifiant="arete1",
        source="noeud1",
        cible="noeud2",
        type_arete=TypeArete.IMPORT
    )
    arete2 = Arete(
        identifiant="arete2",
        source="noeud2",
        cible="noeud1",
        type_arete=TypeArete.IMPORT
    )
    
    modele.ajouter_arete(arete1)
    modele.ajouter_arete(arete2)
    
    cycles = analyseur.detecter_dependances_cycliques()
    assert len(cycles) == 1


def test_analyse_complete_avec_ia():
    """Teste l'analyse complète avec l'IA."""
    modele = ModeleGraphe()
    analyseur = AnalyseurIA(modele)
    
    resultats = analyseur.analyser_avec_ia(activer=True)
    
    assert resultats["active"] == True
    assert "bruit_reduit" in resultats
    assert "couches_detectees" in resultats
    assert "motifs_detectes" in resultats
