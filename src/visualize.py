"""
Module de visualisation professionnel pour l'analyse des galaxies
Supporte matplotlib, plotly et seaborn pour des visualisations interactives
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import matplotlib.patches as patches
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import seaborn as sns
from pathlib import Path

# Configuration du style
sns.set_theme(style="darkgrid", palette="muted")
plt.style.use('seaborn-v0_8-darkgrid')


def plot_galaxy_image(image, center=None, title="Image de la galaxie", cmap='gray', log_scale=False, 
                     interactive=False, save_path=None):
    """
    Affiche l'image de la galaxie avec style professionnel
    
    Args:
        image (ndarray): Image à afficher
        center (tuple): Centre optionnel de la galaxie (y, x) pour marquer
        title (str): Titre du graphique
        cmap (str): Colormap
        log_scale (bool): Utiliser échelle logarithmique
        interactive (bool): Créer une version interactive avec plotly
        save_path (str): Chemin pour sauvegarder la figure
    """
    if interactive:
        # Version interactive avec Plotly
        if log_scale and np.any(image > 0):
            z_data = np.log10(image + 1)
            colorbar_title = "log₁₀(Intensité + 1)"
        else:
            z_data = image
            colorbar_title = "Intensité"
        
        fig = go.Figure(data=go.Heatmap(
            z=z_data,
            colorscale='Greys_r' if cmap == 'gray' else 'Viridis',
            colorbar=dict(title=colorbar_title)
        ))
        
        # Ajouter marqueur du centre si fourni
        if center is not None:
            fig.add_trace(go.Scatter(
                x=[center[1]],
                y=[center[0]],
                mode='markers',
                marker=dict(size=15, symbol='x', color='red', line=dict(width=2)),
                name='Centre',
                showlegend=True
            ))
        
        fig.update_layout(
            title=dict(text=title, font=dict(size=18, family="Arial Black")),
            xaxis_title="X (pixels)",
            yaxis_title="Y (pixels)",
            width=800,
            height=800,
            template="plotly_dark"
        )
        
        if save_path:
            fig.write_html(save_path)
        
        fig.show()
    else:
        # Version matplotlib améliorée
        fig, ax = plt.subplots(figsize=(10, 10), facecolor='white')
        
        if log_scale and np.any(image > 0):
            im = ax.imshow(image, cmap=cmap, norm=LogNorm(vmin=image[image > 0].min()))
        else:
            im = ax.imshow(image, cmap=cmap)
        
        # Ajouter marqueur du centre si fourni
        if center is not None:
            ax.plot(center[1], center[0], 'r+', markersize=20, markeredgewidth=2, label='Centre')
            ax.legend()
        
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('X (pixels)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Y (pixels)', fontsize=12, fontweight='bold')
        
        cbar = plt.colorbar(im, ax=ax, label='Intensité', fraction=0.046, pad=0.04)
        cbar.ax.tick_params(labelsize=10)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()


def plot_galaxy_with_aperture(image, center, radius, title="Galaxie avec ouverture"):
    """
    Affiche l'image avec l'ouverture photométrique
    
    Args:
        image (ndarray): Image de la galaxie
        center (tuple): Centre (y, x)
        radius (float): Rayon de l'ouverture
        title (str): Titre
    """
    fig, ax = plt.subplots(figsize=(8, 8))
    
    ax.imshow(image, cmap='gray')
    
    # Ajouter cercle
    circle = patches.Circle(
        (center[1], center[0]),
        radius,
        linewidth=2,
        edgecolor='red',
        facecolor='none',
        label=f'Ouverture (r={radius:.1f} px)'
    )
    ax.add_patch(circle)
    
    # Marquer le centre
    ax.plot(center[1], center[0], 'r+', markersize=15, markeredgewidth=2)
    
    ax.set_title(title, fontsize=14)
    ax.set_xlabel('X (pixels)')
    ax.set_ylabel('Y (pixels)')
    ax.legend()
    plt.tight_layout()
    plt.show()


def plot_luminosity_profile(radii, surface_brightness, fit_results=None, 
                            title="Profil de luminosité", interactive=False, save_path=None):
    """
    Affiche le profil de luminosité radial avec style professionnel
    
    Args:
        radii (array): Rayons
        surface_brightness (array): Brillance de surface
        fit_results (dict): Résultats d'ajustement optionnels
        title (str): Titre
        interactive (bool): Créer une version interactive avec plotly
        save_path (str): Chemin pour sauvegarder la figure
    """
    if interactive:
        # Version interactive avec Plotly
        fig = go.Figure()
        
        # Données observées
        fig.add_trace(go.Scatter(
            x=radii,
            y=surface_brightness,
            mode='markers',
            name='Données observées',
            marker=dict(size=8, color='#2E86AB', symbol='circle'),
            showlegend=True
        ))
        
        # Ajustements si fournis
        if fit_results:
            r_fine = np.linspace(radii.min(), radii.max(), 200)
            
            if 'exponential' in fit_results and 'error' not in fit_results['exponential']:
                from src.luminosity_profile import exponential_profile
                exp_params = fit_results['exponential']
                y_exp = exponential_profile(r_fine, exp_params['I_0'], exp_params['r_d'])
                fig.add_trace(go.Scatter(
                    x=r_fine,
                    y=y_exp,
                    mode='lines',
                    name=f"Exponentiel (R²={exp_params['r_squared']:.3f})",
                    line=dict(color='#A23B72', width=3)
                ))
            
            if 'sersic' in fit_results and 'error' not in fit_results['sersic']:
                from src.luminosity_profile import sersic_profile
                sersic_params = fit_results['sersic']
                y_sersic = sersic_profile(r_fine, sersic_params['I_e'], 
                                         sersic_params['r_e'], sersic_params['n'])
                fig.add_trace(go.Scatter(
                    x=r_fine,
                    y=y_sersic,
                    mode='lines',
                    name=f"Sérsic n={sersic_params['n']:.2f} (R²={sersic_params['r_squared']:.3f})",
                    line=dict(color='#F18F01', width=3, dash='dash')
                ))
        
        fig.update_layout(
            title=dict(text=title, font=dict(size=18, family="Arial Black")),
            xaxis_title="Rayon (pixels)",
            yaxis_title="Brillance de surface",
            yaxis_type="log",
            width=1000,
            height=600,
            template="plotly_white",
            hovermode='x unified',
            legend=dict(x=0.7, y=0.95, bgcolor='rgba(255,255,255,0.8)')
        )
        
        if save_path:
            fig.write_html(save_path)
        
        fig.show()
    else:
        # Version matplotlib améliorée
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Données observées
        ax.plot(radii, surface_brightness, 'o', color='#2E86AB', 
               label='Données observées', markersize=8, markeredgecolor='white', 
               markeredgewidth=1.5, alpha=0.8)
        
        # Ajustements si fournis
        if fit_results:
            r_fine = np.linspace(radii.min(), radii.max(), 200)
            
            if 'exponential' in fit_results and 'error' not in fit_results['exponential']:
                from src.luminosity_profile import exponential_profile
                exp_params = fit_results['exponential']
                y_exp = exponential_profile(r_fine, exp_params['I_0'], exp_params['r_d'])
                ax.plot(r_fine, y_exp, '-', color='#A23B72',
                       label=f"Exponentiel (R²={exp_params['r_squared']:.3f})", 
                       linewidth=3, alpha=0.9)
            
            if 'sersic' in fit_results and 'error' not in fit_results['sersic']:
                from src.luminosity_profile import sersic_profile
                sersic_params = fit_results['sersic']
                y_sersic = sersic_profile(r_fine, sersic_params['I_e'], 
                                         sersic_params['r_e'], sersic_params['n'])
                ax.plot(r_fine, y_sersic, '--', color='#F18F01',
                       label=f"Sérsic n={sersic_params['n']:.2f} (R²={sersic_params['r_squared']:.3f})",
                       linewidth=3, alpha=0.9)
        
        ax.set_xlabel('Rayon (pixels)', fontsize=14, fontweight='bold')
        ax.set_ylabel('Brillance de surface', fontsize=14, fontweight='bold')
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        ax.set_yscale('log')
        ax.legend(fontsize=11, framealpha=0.9, loc='best')
        ax.grid(True, alpha=0.3, linestyle='--')
        ax.tick_params(labelsize=11)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()


def plot_mass_results(mass_results, interactive=False, save_path=None):
    """
    Affiche un résumé graphique professionnel des résultats de masse
    
    Args:
        mass_results (dict): Résultats du calcul de masse
        interactive (bool): Créer une version interactive avec plotly
        save_path (str): Chemin pour sauvegarder la figure
    """
    if interactive:
        # Version interactive avec Plotly
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=('Composantes de masse', 'Distribution de la masse'),
            specs=[[{"type": "bar"}, {"type": "pie"}]]
        )
        
        # Graphique 1: Barres de comparaison
        masses = [
            mass_results['stellar_mass'],
            mass_results['dark_matter_mass'],
            mass_results['total_mass']
        ]
        labels = ['Masse stellaire', 'Matière noire', 'Masse totale']
        colors = ['#FFD700', '#9B59B6', '#1E3A8A']
        
        for i, (label, mass, color) in enumerate(zip(labels, masses, colors)):
            fig.add_trace(go.Bar(
                x=[label],
                y=[np.log10(mass)],
                name=label,
                marker_color=color,
                text=[f'{mass:.2e} M☉'],
                textposition='outside',
                showlegend=False
            ), row=1, col=1)
        
        # Graphique 2: Diagramme circulaire
        pie_sizes = [mass_results['stellar_mass'], mass_results['dark_matter_mass']]
        pie_labels = ['Matière stellaire', 'Matière noire']
        pie_colors = ['#FFD700', '#9B59B6']
        
        fig.add_trace(go.Pie(
            labels=pie_labels,
            values=pie_sizes,
            marker=dict(colors=pie_colors, line=dict(color='white', width=2)),
            textinfo='label+percent',
            hole=0.3
        ), row=1, col=2)
        
        fig.update_layout(
            height=500,
            width=1200,
            template="plotly_white",
            title_text="Analyse de la masse galactique",
            title_font_size=20,
            title_font_family="Arial Black"
        )
        
        fig.update_yaxes(title_text="log₁₀(Masse [M☉])", row=1, col=1)
        
        if save_path:
            fig.write_html(save_path)
        
        fig.show()
    else:
        # Version matplotlib améliorée avec seaborn
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        # Graphique 1: Comparaison des masses
        masses = [
            mass_results['stellar_mass'],
            mass_results['dark_matter_mass'],
            mass_results['total_mass']
        ]
        labels = ['Masse\nstellaire', 'Matière\nnoire', 'Masse\ntotale']
        colors = ['#FFD700', '#9B59B6', '#1E3A8A']
        
        bars = ax1.bar(labels, np.log10(masses), color=colors, alpha=0.85, 
                      edgecolor='black', linewidth=2)
        ax1.set_ylabel('log₁₀(Masse [M☉])', fontsize=14, fontweight='bold')
        ax1.set_title('Composantes de masse de la galaxie', fontsize=16, fontweight='bold', pad=20)
        ax1.grid(True, alpha=0.3, axis='y', linestyle='--')
        ax1.tick_params(labelsize=12)
        
        # Ajouter valeurs sur les barres
        for bar, mass in zip(bars, masses):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                    f'{mass:.2e} M☉',
                    ha='center', va='bottom', fontsize=11, fontweight='bold')
        
        # Graphique 2: Diagramme circulaire moderne
        sizes = [mass_results['stellar_mass'], mass_results['dark_matter_mass']]
        explode = (0.05, 0.05)
        
        wedges, texts, autotexts = ax2.pie(
            sizes, 
            explode=explode, 
            labels=['Matière stellaire', 'Matière noire'],
            colors=['#FFD700', '#9B59B6'], 
            autopct='%1.1f%%',
            shadow=True, 
            startangle=90,
            textprops={'fontsize': 12, 'fontweight': 'bold'}
        )
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontsize(14)
        
        ax2.set_title('Distribution de la masse', fontsize=16, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()


def create_analysis_report(image, mass_results, radii=None, 
                          surface_brightness=None, fit_results=None, save_path=None):
    """
    Crée un rapport complet professionnel avec plusieurs visualisations
    
    Args:
        image (ndarray): Image de la galaxie
        mass_results (dict): Résultats de masse
        radii (array): Rayons pour profil
        surface_brightness (array): Brillance de surface
        fit_results (dict): Résultats d'ajustement
        save_path (str): Chemin pour sauvegarder la figure
    """
    fig = plt.figure(figsize=(18, 11), facecolor='white')
    gs = fig.add_gridspec(2, 3, hspace=0.35, wspace=0.35)
    
    # Style général
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.sans-serif'] = ['Arial']
    
    # Image de la galaxie
    ax1 = fig.add_subplot(gs[0, 0])
    im1 = ax1.imshow(image, cmap='inferno')
    ax1.set_title('Image de la galaxie', fontsize=13, fontweight='bold', pad=12)
    ax1.set_xlabel('X (pixels)', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Y (pixels)', fontsize=11, fontweight='bold')
    cbar1 = plt.colorbar(im1, ax=ax1, label='Intensité', fraction=0.046)
    cbar1.ax.tick_params(labelsize=9)
    
    # Image en log
    ax2 = fig.add_subplot(gs[0, 1])
    if np.any(image > 0):
        im2 = ax2.imshow(image, cmap='viridis', norm=LogNorm(vmin=image[image > 0].min()))
        cbar2 = plt.colorbar(im2, ax=ax2, label='log(Intensité)', fraction=0.046)
        cbar2.ax.tick_params(labelsize=9)
    ax2.set_title('Échelle logarithmique', fontsize=13, fontweight='bold', pad=12)
    ax2.set_xlabel('X (pixels)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Y (pixels)', fontsize=11, fontweight='bold')
    
    # Histogramme des intensités avec KDE
    ax3 = fig.add_subplot(gs[0, 2])
    data_flat = image.flatten()
    ax3.hist(data_flat, bins=50, color='#2E86AB', alpha=0.7, edgecolor='black', linewidth=0.5)
    
    # Ajouter KDE avec seaborn
    try:
        sns.kdeplot(data=data_flat, ax=ax3, color='#F18F01', linewidth=2.5, 
                   label='KDE', secondary_y=False)
    except:
        pass
    
    ax3.set_xlabel('Intensité', fontsize=11, fontweight='bold')
    ax3.set_ylabel('Fréquence', fontsize=11, fontweight='bold')
    ax3.set_title('Distribution des intensités', fontsize=13, fontweight='bold', pad=12)
    ax3.set_yscale('log')
    ax3.grid(True, alpha=0.3, linestyle='--')
    ax3.legend(fontsize=9)
    
    # Profil de luminosité
    if radii is not None and surface_brightness is not None:
        ax4 = fig.add_subplot(gs[1, :2])
        ax4.plot(radii, surface_brightness, 'o', color='#2E86AB', 
                label='Données', markersize=6, markeredgecolor='white', 
                markeredgewidth=1, alpha=0.8)
        
        if fit_results and 'sersic' in fit_results:
            from src.luminosity_profile import sersic_profile
            r_fine = np.linspace(radii.min(), radii.max(), 200)
            sersic_params = fit_results['sersic']
            if 'error' not in sersic_params:
                y_fit = sersic_profile(r_fine, sersic_params['I_e'],
                                      sersic_params['r_e'], sersic_params['n'])
                ax4.plot(r_fine, y_fit, '-', color='#F18F01', linewidth=3,
                        label=f"Sérsic (n={sersic_params['n']:.2f}, R²={sersic_params['r_squared']:.3f})")
        
        ax4.set_xlabel('Rayon (pixels)', fontsize=11, fontweight='bold')
        ax4.set_ylabel('Brillance de surface', fontsize=11, fontweight='bold')
        ax4.set_title('Profil de luminosité radial', fontsize=13, fontweight='bold', pad=12)
        ax4.set_yscale('log')
        ax4.legend(fontsize=10, framealpha=0.9)
        ax4.grid(True, alpha=0.3, linestyle='--')
    
    # Résultats textuels dans un cadre esthétique
    ax5 = fig.add_subplot(gs[1, 2])
    ax5.axis('off')
    
    results_text = f"""┌─────────────────────────────────────┐
│   RÉSULTATS DE L'ANALYSE            │
└─────────────────────────────────────┘

Luminosité:
   {mass_results['luminosity']:.2e} L☉

Ratio M/L:
   {mass_results['ml_ratio']:.2f}

Masse stellaire:
   {mass_results['stellar_mass']:.2e} M☉
   ({np.log10(mass_results['stellar_mass']):.2f} log₁₀ M☉)

Matière noire:
   {mass_results['dark_matter_mass']:.2e} M☉

Masse totale:
   {mass_results['total_mass']:.2e} M☉
   
% Matière noire:
   {100 * mass_results['dark_matter_mass'] / mass_results['total_mass']:.1f}%
    """
    
    ax5.text(0.05, 0.95, results_text, transform=ax5.transAxes,
            fontsize=10, verticalalignment='top',
            fontfamily='monospace',
            bbox=dict(boxstyle='round,pad=1', facecolor='#E8F4F8', 
                     edgecolor='#2E86AB', linewidth=2, alpha=0.9))
    
    fig.suptitle('RAPPORT D\'ANALYSE DE GALAXIE', fontsize=20, fontweight='bold', y=0.98)
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
    
    plt.show()


def create_interactive_dashboard(image, mass_results, radii=None, 
                                surface_brightness=None, fit_results=None, 
                                save_path="galaxy_analysis_dashboard.html"):
    """
    Crée un tableau de bord interactif complet avec Plotly
    
    Args:
        image (ndarray): Image de la galaxie
        mass_results (dict): Résultats de masse
        radii (array): Rayons pour profil
        surface_brightness (array): Brillance de surface
        fit_results (dict): Résultats d'ajustement
        save_path (str): Chemin pour sauvegarder le fichier HTML
    """
    # Créer une grille de sous-graphiques
    fig = make_subplots(
        rows=2, cols=3,
        subplot_titles=(
            'Image de la galaxie', 
            'Échelle logarithmique', 
            'Distribution des intensités',
            'Profil de luminosité radial', 
            'Composantes de masse', 
            'Statistiques'
        ),
        specs=[
            [{"type": "heatmap"}, {"type": "heatmap"}, {"type": "histogram"}],
            [{"type": "scatter", "colspan": 2}, None, {"type": "table"}]
        ],
        vertical_spacing=0.12,
        horizontal_spacing=0.1
    )
    
    # 1. Image de la galaxie
    fig.add_trace(go.Heatmap(
        z=image,
        colorscale='Inferno',
        showscale=True,
        colorbar=dict(x=0.31, len=0.4, title="Intensité")
    ), row=1, col=1)
    
    # 2. Échelle logarithmique
    if np.any(image > 0):
        log_image = np.log10(image + 1)
        fig.add_trace(go.Heatmap(
            z=log_image,
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(x=0.645, len=0.4, title="log₁₀(I+1)")
        ), row=1, col=2)
    
    # 3. Histogramme des intensités
    fig.add_trace(go.Histogram(
        x=image.flatten(),
        nbinsx=50,
        marker_color='#2E86AB',
        marker_line_color='black',
        marker_line_width=0.5,
        name='Distribution'
    ), row=1, col=3)
    
    # 4. Profil de luminosité
    if radii is not None and surface_brightness is not None:
        fig.add_trace(go.Scatter(
            x=radii,
            y=surface_brightness,
            mode='markers',
            name='Données',
            marker=dict(size=8, color='#2E86AB', symbol='circle')
        ), row=2, col=1)
        
        if fit_results and 'sersic' in fit_results:
            from src.luminosity_profile import sersic_profile
            sersic_params = fit_results['sersic']
            if 'error' not in sersic_params:
                r_fine = np.linspace(radii.min(), radii.max(), 200)
                y_fit = sersic_profile(r_fine, sersic_params['I_e'],
                                      sersic_params['r_e'], sersic_params['n'])
                fig.add_trace(go.Scatter(
                    x=r_fine,
                    y=y_fit,
                    mode='lines',
                    name=f"Sérsic (n={sersic_params['n']:.2f})",
                    line=dict(color='#F18F01', width=3)
                ), row=2, col=1)
    
    # 5. Tableau de statistiques
    stats_data = [
        ['Paramètre', 'Valeur'],
        ['Luminosité', f"{mass_results['luminosity']:.2e} L☉"],
        ['Ratio M/L', f"{mass_results['ml_ratio']:.2f}"],
        ['Masse stellaire', f"{mass_results['stellar_mass']:.2e} M☉"],
        ['Matière noire', f"{mass_results['dark_matter_mass']:.2e} M☉"],
        ['Masse totale', f"{mass_results['total_mass']:.2e} M☉"],
        ['% Matière noire', f"{100 * mass_results['dark_matter_mass'] / mass_results['total_mass']:.1f}%"]
    ]
    
    fig.add_trace(go.Table(
        header=dict(
            values=['<b>Paramètre</b>', '<b>Valeur</b>'],
            fill_color='#2E86AB',
            align='left',
            font=dict(color='white', size=14)
        ),
        cells=dict(
            values=[[row[0] for row in stats_data[1:]], [row[1] for row in stats_data[1:]]],
            fill_color=['#E8F4F8', 'white'],
            align='left',
            font=dict(size=12),
            height=30
        )
    ), row=2, col=3)
    
    # Mise à jour du layout
    fig.update_layout(
        title_text="<b>Tableau de bord d'analyse de galaxie interactif</b>",
        title_font_size=24,
        title_font_family="Arial Black",
        title_x=0.5,
        height=900,
        width=1600,
        showlegend=True,
        template="plotly_white"
    )
    
    # Mise à jour des axes
    fig.update_xaxes(title_text="X (pixels)", row=1, col=1)
    fig.update_yaxes(title_text="Y (pixels)", row=1, col=1)
    fig.update_xaxes(title_text="X (pixels)", row=1, col=2)
    fig.update_yaxes(title_text="Y (pixels)", row=1, col=2)
    fig.update_xaxes(title_text="Intensité", row=1, col=3)
    fig.update_yaxes(title_text="Fréquence", type="log", row=1, col=3)
    fig.update_xaxes(title_text="Rayon (pixels)", row=2, col=1)
    fig.update_yaxes(title_text="Brillance de surface", type="log", row=2, col=1)
    
    # Sauvegarder et afficher
    fig.write_html(save_path)
    print(f"Tableau de bord interactif créé: {save_path}")
    fig.show()
    
    return save_path


# Fonctions wrapper pour compatibilité avec le script d'exemple
def plot_mass_distribution(mass_results, interactive=False, save_path=None):
    """Alias pour plot_mass_results pour compatibilité"""
    return plot_mass_results(mass_results, interactive=interactive, save_path=save_path)

