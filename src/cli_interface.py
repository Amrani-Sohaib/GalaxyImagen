"""
Interface CLI élégante pour l'analyse de galaxies
Utilise Rich pour un affichage professionnel et esthétique
"""

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.layout import Layout
from rich.text import Text
from rich import box
from rich.tree import Tree
import time

console = Console()


class GalaxyAnalysisCLI:
    """Interface CLI professionnelle pour l'analyse de galaxies"""
    
    def __init__(self):
        self.console = console
        
    def print_header(self):
        """Affiche un en-tête élégant"""
        title = Text("GALAXY MASS ANALYZER", style="bold cyan", justify="center")
        subtitle = Text("Estimation de masse via analyse de luminosité", style="italic dim", justify="center")
        
        panel = Panel(
            f"{title}\n{subtitle}",
            border_style="bright_blue",
            box=box.DOUBLE,
            padding=(1, 2)
        )
        
        self.console.print("\n")
        self.console.print(panel)
        self.console.print("\n")
    
    def print_step(self, step_num, title, status="info"):
        """Affiche une étape colorée"""
        colors = {
            "info": "cyan",
            "success": "green",
            "warning": "yellow",
            "error": "red"
        }
        
        icons = {
            "info": "▶",
            "success": "[✓]",
            "warning": "[!]",
            "error": "[X]"
        }
        
        color = colors.get(status, "white")
        icon = icons.get(status, "•")
        
        self.console.print(f"\n[bold {color}]{icon} Étape {step_num}:[/] [white]{title}[/]")
    
    def print_info(self, key, value, indent=2):
        """Affiche une information formatée"""
        spaces = " " * indent
        self.console.print(f"{spaces}[dim]→[/] [cyan]{key}:[/] [white]{value}[/]")
    
    def print_success(self, message):
        """Affiche un message de succès"""
        self.console.print(f"  [green][✓][/] {message}")
    
    def print_warning(self, message):
        """Affiche un avertissement"""
        self.console.print(f"  [yellow]⚠[/] {message}")
    
    def print_error(self, message):
        """Affiche une erreur"""
        self.console.print(f"  [red][X][/] {message}")
    
    def create_results_table(self, mass_results):
        """Crée un tableau élégant des résultats"""
        table = Table(
            title="RÉSULTATS DE L'ANALYSE",
            show_header=True,
            header_style="bold magenta",
            border_style="bright_blue",
            box=box.ROUNDED,
            title_style="bold cyan"
        )
        
        table.add_column("Paramètre", style="cyan", width=25)
        table.add_column("Valeur", style="white", width=30)
        table.add_column("Notation", style="yellow", width=20)
        
        # Luminosité
        lum = mass_results['luminosity']
        table.add_row(
            "☀️  Luminosité",
            f"{lum:.2e} L☉",
            f"10^{np.log10(lum):.2f} L☉"
        )
        
        # Ratio M/L
        table.add_row(
            "⚖️  Ratio M/L",
            f"{mass_results['ml_ratio']:.2f}",
            "-"
        )
        
        table.add_section()
        
        # Masse stellaire
        stellar = mass_results['stellar_mass']
        table.add_row(
            "⭐ Masse stellaire",
            f"{stellar:.2e} M☉",
            f"10^{np.log10(stellar):.2f} M☉",
            style="bright_yellow"
        )
        
        # Matière noire
        dark = mass_results['dark_matter_mass']
        table.add_row(
            "🌑 Matière noire",
            f"{dark:.2e} M☉",
            f"10^{np.log10(dark):.2f} M☉",
            style="bright_magenta"
        )
        
        table.add_section()
        
        # Masse totale
        total = mass_results['total_mass']
        table.add_row(
            "🌌 MASSE TOTALE",
            f"{total:.2e} M☉",
            f"10^{np.log10(total):.2f} M☉",
            style="bold bright_green"
        )
        
        return table
    
    def create_profile_info_table(self, fit_results):
        """Crée un tableau pour les informations du profil"""
        if not fit_results:
            return None
            
        table = Table(
            title="📈 ANALYSE DU PROFIL DE LUMINOSITÉ",
            show_header=True,
            header_style="bold cyan",
            border_style="bright_blue",
            box=box.ROUNDED
        )
        
        table.add_column("Modèle", style="cyan", width=15)
        table.add_column("Paramètres", style="white", width=35)
        table.add_column("R²", style="yellow", width=10)
        table.add_column("Qualité", style="green", width=15)
        
        # Meilleur ajustement
        best = fit_results.get('best_fit', 'inconnu')
        
        # Ajustement exponentiel
        if 'exponential' in fit_results and 'error' not in fit_results['exponential']:
            exp = fit_results['exponential']
            r_squared = exp.get('r_squared', 0)
            quality = "Excellent" if r_squared > 0.95 else "Bon" if r_squared > 0.85 else "Moyen"
            style = "bright_green" if best == 'exponential' else None
            
            params = f"I₀={exp['I_0']:.1f}, r_d={exp['r_d']:.1f}"
            table.add_row(
                "Exponentiel",
                params,
                f"{r_squared:.3f}",
                quality,
                style=style
            )
        
        # Ajustement Sérsic
        if 'sersic' in fit_results and 'error' not in fit_results['sersic']:
            sersic = fit_results['sersic']
            r_squared = sersic.get('r_squared', 0)
            quality = "Excellent" if r_squared > 0.95 else "Bon" if r_squared > 0.85 else "Moyen"
            style = "bright_green" if best == 'sersic' else None
            
            params = f"n={sersic['n']:.2f}, I_e={sersic['I_e']:.1f}, r_e={sersic['r_e']:.1f}"
            table.add_row(
                "Sérsic",
                params,
                f"{r_squared:.3f}",
                quality,
                style=style
            )
        
        return table
    
    def create_progress_bar(self, description="Analyse en cours"):
        """Crée une barre de progression élégante"""
        return Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(complete_style="cyan", finished_style="green"),
            TaskProgressColumn(),
            console=self.console
        )
    
    def print_comparison(self, label1, value1, label2, value2):
        """Affiche une comparaison côte à côte"""
        table = Table(
            show_header=False,
            box=box.SIMPLE,
            padding=(0, 2)
        )
        
        table.add_column(style="cyan")
        table.add_column(style="white")
        table.add_column(style="cyan")
        table.add_column(style="white")
        
        table.add_row(label1, str(value1), label2, str(value2))
        
        self.console.print(table)
    
    def print_summary_panel(self, title, content):
        """Affiche un panneau récapitulatif"""
        panel = Panel(
            content,
            title=f"[bold]{title}[/]",
            border_style="bright_blue",
            box=box.ROUNDED,
            padding=(1, 2)
        )
        self.console.print("\n")
        self.console.print(panel)
    
    def print_galaxy_tree(self, galaxy_info):
        """Affiche une arborescence d'informations sur la galaxie"""
        tree = Tree("🌌 [bold cyan]Informations sur la galaxie[/]")
        
        # Propriétés observées
        observed = tree.add("📸 [yellow]Propriétés observées[/]")
        observed.add(f"Type: {galaxy_info.get('type', 'inconnu')}")
        observed.add(f"Distance: {galaxy_info.get('distance', 'N/A')} Mpc")
        observed.add(f"Dimensions: {galaxy_info.get('dimensions', 'N/A')}")
        
        # Résultats photométriques
        photo = tree.add("💡 [yellow]Photométrie[/]")
        photo.add(f"Flux total: {galaxy_info.get('flux', 'N/A')}")
        photo.add(f"Luminosité: {galaxy_info.get('luminosity', 'N/A')}")
        photo.add(f"Rayon effectif: {galaxy_info.get('radius', 'N/A')}")
        
        # Résultats de masse
        mass = tree.add("⚖️  [yellow]Masse[/]")
        mass.add(f"Masse stellaire: {galaxy_info.get('stellar_mass', 'N/A')}")
        mass.add(f"Matière noire: {galaxy_info.get('dark_matter', 'N/A')}")
        mass.add(f"Masse totale: {galaxy_info.get('total_mass', 'N/A')}")
        
        self.console.print("\n")
        self.console.print(tree)
    
    def print_footer(self):
        """Affiche un pied de page élégant"""
        self.console.print("\n")
        footer = Panel(
            "[dim]Analyse terminée avec succès ✨\n"
            "[/dim][cyan]Galaxy Mass Analyzer[/] [dim]- Outil d'analyse astronomique professionnelle[/]",
            border_style="bright_blue",
            box=box.SIMPLE
        )
        self.console.print(footer)
        self.console.print("\n")


# Import numpy pour les calculs
import numpy as np
