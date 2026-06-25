"""
Interface en ligne de commande pour Archiviz.
"""

import sys
import click
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

from archiviz.serveur.serveur_web import ServeurWeb
from archiviz.assistance_ia.analyseur_ia import AnalyseurIA


console = Console()


@click.group()
@click.version_option(version="0.1.1")
def cli():
    """Archiviz - Visualisation interactive et en temps réel de l'architecture de projets logiciels."""
    pass


@cli.command()
@click.option(
    "--repertoire",
    "-r",
    default=".",
    help="Répertoire du projet à analyser (défaut : répertoire courant)",
    type=click.Path(exists=True, file_okay=False, dir_okay=True)
)
@click.option(
    "--port",
    "-p",
    default=8000,
    help="Port du serveur web (défaut : 8000)",
    type=int
)
@click.option(
    "--hote",
    "-H",
    default="localhost",
    help="Hôte du serveur (défaut : localhost)",
    type=str
)
@click.option(
    "--ignore",
    "-i",
    help="Patterns de fichiers à ignorer (séparés par des virgules)",
    type=str
)
@click.option(
    "--ia",
    "--assistance-ia",
    is_flag=True,
    help="Activer l'assistance IA pour la réduction du bruit et la détection de motifs"
)
def start(repertoire, port, hote, ignore, ia):
    """Lance l'analyse et le serveur web."""
    
    console.print(Panel.fit(
        "[bold blue] Archiviz[/bold blue]\n\n"
        "Visualisation interactive et en temps réel de l'architecture de projets logiciels",
        title="Bienvenue"
    ))
    
    # Convertir le chemin en absolu
    chemin_repertoire = Path(repertoire).resolve()
    
    console.print(f"\n[green]✓[/green] Répertoire à analyser : [bold]{chemin_repertoire}[/bold]")
    console.print(f"[green]✓[/green] Serveur sur : [bold]{hote}:{port}[/bold]")
    
    if ia:
        console.print(f"[green]✓[/green] Assistance IA : [bold]activée[/bold]")
    
    # Créer le serveur web
    serveur = ServeurWeb(hote=hote, port=port)
    
    # Configurer les patterns d'ignore
    if ignore:
        patterns = [p.strip() for p in ignore.split(",")]
        serveur.gestionnaire_analyse.definir_patterns_ignore(patterns)
        console.print(f"[green]✓[/green] Patterns d'ignore : {len(patterns)}")
    
    # Activer l'assistance IA si demandé
    if ia:
        analyseur_ia = AnalyseurIA(serveur.modele_graphe)
        console.print("\n[yellow]⚡[/yellow] Analyse avec IA en cours...")
        resultats_ia = analyseur_ia.analyser_avec_ia(activer=True)
        
        if resultats_ia["bruit_reduit"]:
            console.print("[green]✓[/green] Bruit réduit")
        
        if resultats_ia["couches_detectees"]:
            console.print(f"[green]✓[/green] {len(resultats_ia['couches_detectees'])} couches détectées")
        
        if resultats_ia["motifs_detectes"]:
            console.print(f"[green]✓[/green] {len(resultats_ia['motifs_detectes'])} motifs détectés")
        
        if resultats_ia["dependances_cycliques"]:
            console.print(f"[yellow]⚠[/yellow] {len(resultats_ia['dependances_cycliques'])} dépendances cycliques détectées")
        
        if resultats_ia["points_fragilite"]:
            console.print(f"[yellow]⚠[/yellow] {len(resultats_ia['points_fragilite'])} points de fragilité détectés")
    
    # Analyser le projet
    console.print("\n[yellow]⚡[/yellow] Analyse du projet en cours...")
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        tache_analyse = progress.add_task("Analyse des fichiers...", total=None)
        
        try:
            serveur.analyser_projet(str(chemin_repertoire))
            progress.update(tache_analyse, completed=True)
        except Exception as e:
            console.print(f"[red]✗[/red] Erreur lors de l'analyse : {e}")
            sys.exit(1)
    
    # Afficher les statistiques
    stats = serveur.gestionnaire_analyse.obtenir_statistiques()
    
    table = Table(title="Statistiques de l'analyse")
    table.add_column("Métrique", style="cyan")
    table.add_column("Valeur", style="magenta")
    
    table.add_row("Composants", str(stats["nombre_noeuds"]))
    table.add_row("Relations", str(stats["nombre_aretes"]))
    table.add_row("Langages", ", ".join(stats["langages_detectes"]))
    
    for type_noeud, nombre in stats["types_noeuds"].items():
        table.add_row(f"  - {type_noeud}", str(nombre))
    
    console.print(table)
    
    # Démarrer le serveur
    console.print(f"\n[green]✓[/green] Analyse terminée avec succès !")
    console.print(f"\n[bold cyan]🌐 Serveur démarré sur http://{hote}:{port}[/bold cyan]")
    console.print("[dim]Appuyez sur Ctrl+C pour arrêter[/dim]\n")
    
    try:
        serveur.demarrer()
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠[/yellow] Arrêt du serveur...")
        serveur.arreter()
        console.print("[green]✓[/green] Serveur arrêté")


@cli.command()
@click.option(
    "--repertoire",
    "-r",
    default=".",
    help="Répertoire du projet à analyser (défaut : répertoire courant)",
    type=click.Path(exists=True, file_okay=False, dir_okay=True)
)
def analyser(repertoire):
    """Analyse un projet sans lancer le serveur web."""
    
    from archiviz.graphe.modele_graphe import ModeleGraphe
    from archiviz.analyseur.gestionnaire_analyse import GestionnaireAnalyse
    
    chemin_repertoire = Path(repertoire).resolve()
    
    console.print(f"[yellow]⚡[/yellow] Analyse de : {chemin_repertoire}")
    
    modele_graphe = ModeleGraphe()
    gestionnaire_analyse = GestionnaireAnalyse(modele_graphe)
    
    try:
        gestionnaire_analyse.analyser_repertoire(str(chemin_repertoire))
    except Exception as e:
        console.print(f"[red]✗[/red] Erreur : {e}")
        sys.exit(1)
    
    stats = gestionnaire_analyse.obtenir_statistiques()
    
    table = Table(title="Statistiques")
    table.add_column("Métrique", style="cyan")
    table.add_column("Valeur", style="magenta")
    
    table.add_row("Composants", str(stats["nombre_noeuds"]))
    table.add_row("Relations", str(stats["nombre_aretes"]))
    table.add_row("Langages", ", ".join(stats["langages_detectes"]))
    
    console.print(table)


@cli.command()
def version():
    """Affiche la version d'Archiviz."""
    console.print("[bold blue]Archiviz[/bold blue] version [green]0.1.1[/green]")


def main():
    """Point d'entrée principal de la CLI."""
    cli()


if __name__ == "__main__":
    main()
