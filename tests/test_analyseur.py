"""
Tests pour les analyseurs de code.
"""

import pytest
from pathlib import Path
import tempfile
import os

from archiviz.graphe.modele_graphe import ModeleGraphe
from archiviz.analyseur.gestionnaire_analyse import GestionnaireAnalyse
from archiviz.analyseur.adaptateur_python import AdaptateurPython


def test_adaptateur_python():
    """Teste l'adaptateur Python."""
    modele = ModeleGraphe()
    adaptateur = AdaptateurPython(modele)
    
    assert adaptateur.langage == "python"
    assert ".py" in adaptateur.extensions_fichiers


def test_analyse_fichier_python():
    """Teste l'analyse d'un fichier Python."""
    modele = ModeleGraphe()
    adaptateur = AdaptateurPython(modele)
    
    # Créer un fichier temporaire Python
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write("""
import os
import sys

class MaClasse:
    def __init__(self):
        self.valeur = 42
    
    def methode(self):
        return self.valeur

def ma_fonction():
    return "Bonjour"
""")
        chemin_fichier = f.name
    
    try:
        adaptateur.analyser_fichier(chemin_fichier)
        assert len(modele.noeuds) > 0
    finally:
        os.unlink(chemin_fichier)


def test_gestionnaire_analyse():
    """Teste le gestionnaire d'analyse."""
    modele = ModeleGraphe()
    gestionnaire = GestionnaireAnalyse(modele)
    
    assert len(gestionnaire.adaptateurs) > 0
    assert gestionnaire.trouver_adaptateur("test.py") is not None
    assert gestionnaire.trouver_adaptateur("test.js") is not None


def test_analyse_repertoire():
    """Teste l'analyse d'un répertoire."""
    modele = ModeleGraphe()
    gestionnaire = GestionnaireAnalyse(modele)
    
    # Créer un répertoire temporaire avec des fichiers
    with tempfile.TemporaryDirectory() as tmpdir:
        # Créer un fichier Python
        chemin_python = Path(tmpdir) / "test.py"
        chemin_python.write_text("def test(): pass")
        
        # Créer un fichier JavaScript
        chemin_js = Path(tmpdir) / "test.js"
        chemin_js.write_text("function test() {}")
        
        gestionnaire.analyser_repertoire(tmpdir)
        
        assert len(modele.noeuds) > 0
        stats = gestionnaire.obtenir_statistiques()
        assert stats["nombre_noeuds"] > 0
