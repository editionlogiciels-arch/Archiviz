"""
Tests pour le modèle de graphe.
"""

import pytest
from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.graphe.noeud import Noeud, TypeNoeud, CoucheArchitecture
from archiviz.graphe.arete import Arete, TypeArete, ForceArete


def test_creation_modele_graphe():
    """Teste la création d'un modèle de graphe."""
    modele = ModeleGraphe()
    assert len(modele.noeuds) == 0
    assert len(modele.aretes) == 0


def test_ajout_noeud():
    """Teste l'ajout d'un nœud au graphe."""
    modele = ModeleGraphe()
    noeud = Noeud(
        identifiant="test_id",
        type_noeud=TypeNoeud.FICHIER,
        nom="test.py",
        chemin="/chemin"
    )
    modele.ajouter_noeud(noeud)
    assert len(modele.noeuds) == 1
    assert modele.obtenir_noeud("test_id") == noeud


def test_suppression_noeud():
    """Teste la suppression d'un nœud du graphe."""
    modele = ModeleGraphe()
    noeud = Noeud(
        identifiant="test_id",
        type_noeud=TypeNoeud.FICHIER,
        nom="test.py",
        chemin="/chemin"
    )
    modele.ajouter_noeud(noeud)
    modele.supprimer_noeud("test_id")
    assert len(modele.noeuds) == 0
    assert modele.obtenir_noeud("test_id") is None


def test_ajout_arete():
    """Teste l'ajout d'une arête au graphe."""
    modele = ModeleGraphe()
    
    noeud1 = Noeud(
        identifiant="noeud1",
        type_noeud=TypeNoeud.FICHIER,
        nom="test1.py",
        chemin="/chemin"
    )
    noeud2 = Noeud(
        identifiant="noeud2",
        type_noeud=TypeNoeud.MODULE,
        nom="module",
        chemin="/chemin"
    )
    
    modele.ajouter_noeud(noeud1)
    modele.ajouter_noeud(noeud2)
    
    arete = Arete(
        identifiant="arete1",
        source="noeud1",
        cible="noeud2",
        type_arete=TypeArete.IMPORT
    )
    modele.ajouter_arete(arete)
    
    assert len(modele.aretes) == 1
    assert modele.obtenir_arete("arete1") == arete


def test_detection_cycles():
    """Teste la détection de cycles dans le graphe."""
    modele = ModeleGraphe()
    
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
    noeud3 = Noeud(
        identifiant="noeud3",
        type_noeud=TypeNoeud.FICHIER,
        nom="test3.py",
        chemin="/chemin"
    )
    
    modele.ajouter_noeud(noeud1)
    modele.ajouter_noeud(noeud2)
    modele.ajouter_noeud(noeud3)
    
    arete1 = Arete(
        identifiant="arete1",
        source="noeud1",
        cible="noeud2",
        type_arete=TypeArete.IMPORT
    )
    arete2 = Arete(
        identifiant="arete2",
        source="noeud2",
        cible="noeud3",
        type_arete=TypeArete.IMPORT
    )
    arete3 = Arete(
        identifiant="arete3",
        source="noeud3",
        cible="noeud1",
        type_arete=TypeArete.IMPORT
    )
    
    modele.ajouter_arete(arete1)
    modele.ajouter_arete(arete2)
    modele.ajouter_arete(arete3)
    
    cycles = modele.detecter_cycles()
    assert len(cycles) == 1


def test_serialisation():
    """Teste la sérialisation du graphe en dictionnaire."""
    modele = ModeleGraphe()
    
    noeud = Noeud(
        identifiant="test_id",
        type_noeud=TypeNoeud.FICHIER,
        nom="test.py",
        chemin="/chemin"
    )
    modele.ajouter_noeud(noeud)
    
    donnees = modele.vers_dictionnaire()
    assert "noeuds" in donnees
    assert "aretes" in donnees
    assert "statistiques" in donnees
    assert len(donnees["noeuds"]) == 1
