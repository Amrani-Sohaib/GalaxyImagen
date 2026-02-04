"""
Script d'exemple complet pour l'analyse de galaxies
Démontre toutes les fonctionnalités principales du projet
"""

import sys
import os

# Ajouter le dossier parent au path pour importer les modules src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import numpy as np
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich import box

from src.image_loader import load_galaxy_image, preprocess_image, generate_synthetic_galaxy
from src.photometry import find_galaxy_center, calculate_total_flux, calculate_luminosity
from src.mass_calculator import GalaxyMassEstimator
from src.luminosity_profile import LuminosityProfileAnalyzer
from src.visualize import (
    plot_galaxy_image, 
    plot_luminosity_profile, 
    plot_mass_distribution,
    create_interactive_dashboard
)
from src.report_generator import GalaxyReportGenerator
from src.cli_interface import GalaxyAnalysisCLI

console = Console()
cli = GalaxyAnalysisCLI()


def show_menu():
    """Affiche le menu principal"""
    console.print("\n")
    panel = Panel(
        "[cyan]1.[/cyan] 🌀 Analyser une galaxie spirale synthétique\n"
        "[cyan]2.[/cyan] ⭕ Analyser une galaxie elliptique synthétique\n"
        "[cyan]3.[/cyan] 📁 Analyser votre propre image\n"
        "[cyan]4.[/cyan] 🎨 Démo complète avec visualisations interactives\n"
        "[cyan]5.[/cyan] 🚪 Quitter",
        title="[bold cyan]🌌 Menu Principal 🌌[/bold cyan]",
        border_style="bright_blue",
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print(panel)
    
    choice = Prompt.ask(
        "[bold yellow]Choisissez une option[/bold yellow]",
        choices=["1", "2", "3", "4", "5"],
        default="4"
    )
    return choice


def analyze_synthetic_galaxy(galaxy_type='spiral'):
    """Analyse une galaxie synthétique"""
    cli.print_header()
    
    console.print(f"\n[cyan]Génération d'une galaxie {galaxy_type} synthétique...[/cyan]")
    
    # Générer une galaxie synthétique
    if galaxy_type == 'spiral':
        image = generate_synthetic_galaxy(size=200, galaxy_type='spiral', noise_level=0.05)
        type_name = 'spiral_blue'
    else:
        image = generate_synthetic_galaxy(size=200, galaxy_type='elliptical', noise_level=0.05)
        type_name = 'elliptical'
    
    # Prétraiter
    cli.print_step(1, "Prétraitement de l'image", "info")
    image_processed = preprocess_image(image, subtract_bg=True, normalize=True)
    
    # Analyse photométrique
    cli.print_step(2, "Analyse photométrique", "info")
    distance_mpc = 15.0  # Distance en mégaparsecs
    
    center = find_galaxy_center(image_processed)
    total_flux = calculate_total_flux(image_processed, center)
    luminosity = calculate_luminosity(total_flux, distance_mpc, pixel_scale=0.396)
    
    # Estimation de masse
    cli.print_step(3, "Estimation de la masse", "info")
    estimator = GalaxyMassEstimator(
        image_processed,
        distance_mpc=distance_mpc,
        galaxy_type=type_name
    )
    mass_results = estimator.calculate_total_mass(include_dark_matter=True)
    
    # Afficher les résultats
    display_results(mass_results, center, luminosity)
    
    # Visualisations
    if Confirm.ask("\n[yellow]Générer des visualisations?[/yellow]", default=True):
        cli.print_step(4, "Génération des visualisations", "info")
        
        plot_galaxy_image(image_processed, center, save_path=f"galaxy_{galaxy_type}.png")
        plot_mass_distribution(mass_results, save_path=f"mass_{galaxy_type}.png")
        
        console.print("[green]✓[/green] Visualisations sauvegardées!")
    
    # Rapport HTML
    if Confirm.ask("\n[yellow]Générer un rapport HTML?[/yellow]", default=True):
        cli.print_step(5, "Génération du rapport", "info")
        
        report_gen = GalaxyReportGenerator(output_dir="reports")
        report_path = report_gen.generate_report(
            image_processed,
            mass_results,
            galaxy_name=f"Galaxie {galaxy_type.capitalize()} Synthétique"
        )
        
        console.print(f"[green]✓[/green] Rapport généré: {report_path}")
    
    cli.print_step(6, "Analyse terminée!", "success")


def analyze_custom_image():
    """Analyse une image fournie par l'utilisateur"""
    cli.print_header()
    
    filepath = Prompt.ask("[bold yellow]Chemin vers votre image[/bold yellow]")
    
    if not os.path.exists(filepath):
        console.print("[red]✗[/red] Fichier introuvable!")
        return
    
    # Charger l'image
    cli.print_step(1, "Chargement de l'image", "info")
    try:
        image, header = load_galaxy_image(filepath)
        console.print("[green]✓[/green] Image chargée avec succès!")
    except Exception as e:
        console.print(f"[red]✗[/red] Erreur: {e}")
        return
    
    # Prétraiter
    cli.print_step(2, "Prétraitement", "info")
    image_processed = preprocess_image(image, subtract_bg=True, normalize=True)
    
    # Paramètres
    distance_mpc = float(Prompt.ask("[yellow]Distance de la galaxie (Mpc)[/yellow]", default="15.0"))
    
    console.print("\n[cyan]Types de galaxies disponibles:[/cyan]")
    console.print("  1. spiral_blue   - Spirale bleue (jeunes étoiles)")
    console.print("  2. spiral_red    - Spirale rouge (population mixte)")
    console.print("  3. elliptical    - Elliptique (vieilles étoiles)")
    console.print("  4. irregular     - Irrégulière (formation active)\n")
    
    types_map = {
        "1": "spiral_blue",
        "2": "spiral_red",
        "3": "elliptical",
        "4": "irregular"
    }
    type_choice = Prompt.ask("[yellow]Type de galaxie[/yellow]", choices=["1", "2", "3", "4"], default="1")
    galaxy_type = types_map[type_choice]
    
    # Analyse
    cli.print_step(3, "Analyse photométrique", "info")
    center = find_galaxy_center(image_processed)
    total_flux = calculate_total_flux(image_processed, center)
    luminosity = calculate_luminosity(total_flux, distance_mpc)
    
    cli.print_step(4, "Estimation de masse", "info")
    estimator = GalaxyMassEstimator(image_processed, distance_mpc, galaxy_type)
    mass_results = estimator.calculate_total_mass(include_dark_matter=True)
    
    # Résultats
    display_results(mass_results, center, luminosity)
    
    # Rapport
    if Confirm.ask("\n[yellow]Générer un rapport HTML complet?[/yellow]", default=True):
        report_gen = GalaxyReportGenerator(output_dir="reports")
        galaxy_name = Prompt.ask("[yellow]Nom de la galaxie[/yellow]", default="Ma Galaxie")
        report_path = report_gen.generate_report(image_processed, mass_results, galaxy_name)
        console.print(f"[green]✓[/green] Rapport: {report_path}")


def demo_complete():
    """Démonstration complète avec toutes les fonctionnalités"""
    cli.print_header()
    
    console.print("[bold cyan]🎨 Démonstration Complète 🎨[/bold cyan]\n")
    console.print("Cette démo va générer une galaxie spirale et créer toutes les visualisations.\n")
    
    # Génération
    console.print("[cyan]Génération de la galaxie...[/cyan]")
    image = generate_synthetic_galaxy(size=200, galaxy_type='spiral', noise_level=0.05)
    image_processed = preprocess_image(image, subtract_bg=True)
    
    # Analyse complète
    console.print("[cyan]Analyse photométrique...[/cyan]")
    distance_mpc = 15.0
    center = find_galaxy_center(image_processed)
    total_flux = calculate_total_flux(image_processed, center)
    
    console.print("[cyan]Estimation de masse...[/cyan]")
    estimator = GalaxyMassEstimator(image_processed, distance_mpc, 'spiral_blue')
    mass_results = estimator.calculate_total_mass(include_dark_matter=True)
    
    # Analyse du profil
    console.print("[cyan]Analyse du profil de luminosité...[/cyan]")
    from src.photometry import calculate_surface_brightness_profile
    radii, sb = calculate_surface_brightness_profile(image_processed, center)
    
    analyzer = LuminosityProfileAnalyzer(radii, sb)
    fit_results = analyzer.fit_all_profiles()
    
    # Affichage
    display_results(mass_results, center, calculate_luminosity(total_flux, distance_mpc))
    
    # Toutes les visualisations
    console.print("\n[bold cyan]Génération des visualisations...[/bold cyan]")
    
    plot_galaxy_image(image_processed, center, save_path="demo_galaxy.png")
    console.print("[green]✓[/green] Image de la galaxie sauvegardée")
    
    plot_luminosity_profile(radii, sb, fit_results, save_path="demo_profile.png")
    console.print("[green]✓[/green] Profil de luminosité sauvegardé")
    
    plot_mass_distribution(mass_results, save_path="demo_mass.png")
    console.print("[green]✓[/green] Distribution de masse sauvegardée")
    
    # Dashboard interactif
    console.print("\n[cyan]Création du tableau de bord interactif...[/cyan]")
    create_interactive_dashboard(
        image_processed,
        mass_results,
        save_path="demo_dashboard.html"
    )
    console.print("[green]✓[/green] Dashboard HTML créé: demo_dashboard.html")
    
    # Rapport
    console.print("\n[cyan]Génération du rapport professionnel...[/cyan]")
    report_gen = GalaxyReportGenerator(output_dir="reports")
    report_path = report_gen.generate_report(
        image_processed,
        mass_results,
        galaxy_name="Galaxie Spirale Démo"
    )
    console.print(f"[green]✓[/green] Rapport complet: {report_path}")
    
    console.print("\n[bold green]✨ Démonstration terminée avec succès! ✨[/bold green]")


def display_results(mass_results, center, luminosity):
    """Affiche les résultats dans un tableau élégant"""
    console.print("\n")
    
    # Tableau photométrique
    table = Table(title="📊 Résultats Photométriques", box=box.ROUNDED, border_style="cyan")
    table.add_column("Paramètre", style="cyan", no_wrap=True)
    table.add_column("Valeur", style="yellow")
    
    table.add_row("Centre (y, x)", f"{center[0]:.1f}, {center[1]:.1f} pixels")
    table.add_row("Luminosité", f"{luminosity:.2e} L☉")
    
    console.print(table)
    
    # Tableau de masse
    table2 = Table(title="⭐ Résultats de Masse", box=box.ROUNDED, border_style="green")
    table2.add_column("Composante", style="cyan")
    table2.add_column("Valeur", style="yellow", justify="right")
    table2.add_column("log₁₀(M/M☉)", style="magenta", justify="right")
    
    table2.add_row(
        "💫 Luminosité",
        f"{mass_results['luminosity']:.2e} L☉",
        f"{np.log10(mass_results['luminosity']):.2f}"
    )
    table2.add_row(
        "⚖️  Ratio M/L",
        f"{mass_results['ml_ratio']:.2f}",
        "—"
    )
    table2.add_row(
        "⭐ Masse stellaire",
        f"{mass_results['stellar_mass']:.2e} M☉",
        f"{np.log10(mass_results['stellar_mass']):.2f}"
    )
    
    if 'dark_matter_mass' in mass_results:
        table2.add_row(
            "🌑 Matière noire",
            f"{mass_results['dark_matter_mass']:.2e} M☉",
            f"{np.log10(mass_results['dark_matter_mass']):.2f}"
        )
        table2.add_row(
            "🌌 Masse TOTALE",
            f"{mass_results['total_mass']:.2e} M☉",
            f"{np.log10(mass_results['total_mass']):.2f}",
            style="bold green"
        )
    
    console.print(table2)
    console.print("\n")


def main():
    """Point d'entrée principal"""
    try:
        while True:
            choice = show_menu()
            
            if choice == "1":
                analyze_synthetic_galaxy('spiral')
            elif choice == "2":
                analyze_synthetic_galaxy('elliptical')
            elif choice == "3":
                analyze_custom_image()
            elif choice == "4":
                demo_complete()
            elif choice == "5":
                console.print("\n[cyan]👋 Au revoir![/cyan]\n")
                break
            
            if choice in ["1", "2", "3", "4"]:
                input("\n[dim]Appuyez sur Entrée pour continuer...[/dim]")
    
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Interrompu par l'utilisateur.[/yellow]")
    except Exception as e:
        console.print(f"\n[red]Erreur: {e}[/red]")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
