"""
Module d'analyse d'images avancée pour les galaxies
Contient des fonctions pour la segmentation, l'analyse de contours, gradients, etc.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm, PowerNorm
import matplotlib.patches as patches
from scipy import ndimage
from skimage import filters, segmentation, feature, morphology, measure
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')


def plot_galaxy_contours(image, title="Analyse des contours", n_levels=15, save_path=None):
    """
    Affiche l'image avec des contours de niveaux d'intensité
    
    Args:
        image (ndarray): Image de la galaxie
        title (str): Titre
        n_levels (int): Nombre de niveaux de contour
        save_path (str): Chemin pour sauvegarder
    """
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    
    # Image originale
    ax1 = axes[0]
    im1 = ax1.imshow(image, cmap='inferno')
    ax1.set_title('Image originale', fontsize=14, fontweight='bold')
    ax1.set_xlabel('X (pixels)', fontweight='bold')
    ax1.set_ylabel('Y (pixels)', fontweight='bold')
    plt.colorbar(im1, ax=ax1, label='Intensité', fraction=0.046)
    
    # Contours remplis
    ax2 = axes[1]
    if np.any(image > 0):
        levels = np.logspace(np.log10(image[image > 0].min()), 
                           np.log10(image.max()), n_levels)
        cf = ax2.contourf(image, levels=levels, cmap='viridis', alpha=0.85)
        plt.colorbar(cf, ax=ax2, label='Intensité', fraction=0.046)
    ax2.set_title('Contours remplis', fontsize=14, fontweight='bold')
    ax2.set_xlabel('X (pixels)', fontweight='bold')
    ax2.set_ylabel('Y (pixels)', fontweight='bold')
    
    # Contours seuls sur l'image
    ax3 = axes[2]
    ax3.imshow(image, cmap='gray', alpha=0.6)
    if np.any(image > 0):
        contours = ax3.contour(image, levels=levels, colors='red', 
                              linewidths=2, alpha=0.8)
        ax3.clabel(contours, inline=True, fontsize=8, fmt='%1.0f')
    ax3.set_title('Contours superposés', fontsize=14, fontweight='bold')
    ax3.set_xlabel('X (pixels)', fontweight='bold')
    ax3.set_ylabel('Y (pixels)', fontweight='bold')
    
    plt.suptitle(title, fontsize=16, fontweight='bold', y=1.02)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()


def plot_galaxy_segmentation(image, title="Segmentation de la galaxie", save_path=None):
    """
    Effectue et visualise la segmentation de la galaxie
    
    Args:
        image (ndarray): Image de la galaxie
        title (str): Titre
        save_path (str): Chemin pour sauvegarder
    """
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    
    # Image originale
    axes[0, 0].imshow(image, cmap='gray')
    axes[0, 0].set_title('Image originale', fontsize=12, fontweight='bold')
    axes[0, 0].axis('off')
    
    # Seuillage Otsu
    try:
        threshold = filters.threshold_otsu(image)
        binary = image > threshold
        axes[0, 1].imshow(binary, cmap='gray')
        axes[0, 1].set_title(f'Seuillage Otsu (t={threshold:.1f})', fontsize=12, fontweight='bold')
        axes[0, 1].axis('off')
    except:
        axes[0, 1].text(0.5, 0.5, 'Erreur Otsu', ha='center', va='center')
        axes[0, 1].axis('off')
        binary = image > np.median(image)
    
    # Seuillage multiple (3 niveaux)
    thresholds = [np.percentile(image[image > 0], p) for p in [50, 75, 90]]
    segmented = np.zeros_like(image)
    for i, t in enumerate(thresholds):
        segmented[image > t] = i + 1
    axes[0, 2].imshow(segmented, cmap='jet')
    axes[0, 2].set_title('Segmentation multi-niveaux', fontsize=12, fontweight='bold')
    axes[0, 2].axis('off')
    
    # Détection des bords (Canny)
    try:
        edges = feature.canny(image, sigma=2)
        axes[1, 0].imshow(edges, cmap='gray')
        axes[1, 0].set_title('Détection de bords (Canny)', fontsize=12, fontweight='bold')
        axes[1, 0].axis('off')
    except:
        axes[1, 0].text(0.5, 0.5, 'Erreur Canny', ha='center', va='center')
        axes[1, 0].axis('off')
    
    # Morphologie: fermeture
    closed = morphology.closing(binary, morphology.disk(5))
    axes[1, 1].imshow(closed, cmap='gray')
    axes[1, 1].set_title('Fermeture morphologique', fontsize=12, fontweight='bold')
    axes[1, 1].axis('off')
    
    # Étiquetage des régions
    labeled = measure.label(closed)
    axes[1, 2].imshow(labeled, cmap='nipy_spectral')
    axes[1, 2].set_title(f'Régions ({labeled.max()} détectées)', fontsize=12, fontweight='bold')
    axes[1, 2].axis('off')
    
    plt.suptitle(title, fontsize=16, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()
    
    return {'binary': binary, 'segmented': segmented, 'labeled': labeled}


def plot_galaxy_gradients(image, title="Analyse des gradients", save_path=None):
    """
    Visualise les gradients et les structures de l'image
    
    Args:
        image (ndarray): Image de la galaxie
        title (str): Titre
        save_path (str): Chemin pour sauvegarder
    """
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    
    # Image originale
    axes[0, 0].imshow(image, cmap='inferno')
    axes[0, 0].set_title('Image originale', fontsize=12, fontweight='bold')
    axes[0, 0].axis('off')
    
    # Gradient en X
    grad_x = ndimage.sobel(image, axis=1)
    im1 = axes[0, 1].imshow(grad_x, cmap='RdBu')
    axes[0, 1].set_title('Gradient X (Sobel)', fontsize=12, fontweight='bold')
    axes[0, 1].axis('off')
    plt.colorbar(im1, ax=axes[0, 1], fraction=0.046)
    
    # Gradient en Y
    grad_y = ndimage.sobel(image, axis=0)
    im2 = axes[0, 2].imshow(grad_y, cmap='RdBu')
    axes[0, 2].set_title('Gradient Y (Sobel)', fontsize=12, fontweight='bold')
    axes[0, 2].axis('off')
    plt.colorbar(im2, ax=axes[0, 2], fraction=0.046)
    
    # Magnitude du gradient
    grad_mag = np.sqrt(grad_x**2 + grad_y**2)
    im3 = axes[1, 0].imshow(grad_mag, cmap='hot')
    axes[1, 0].set_title('Magnitude du gradient', fontsize=12, fontweight='bold')
    axes[1, 0].axis('off')
    plt.colorbar(im3, ax=axes[1, 0], fraction=0.046)
    
    # Direction du gradient
    grad_dir = np.arctan2(grad_y, grad_x)
    im4 = axes[1, 1].imshow(grad_dir, cmap='hsv')
    axes[1, 1].set_title('Direction du gradient', fontsize=12, fontweight='bold')
    axes[1, 1].axis('off')
    plt.colorbar(im4, ax=axes[1, 1], fraction=0.046)
    
    # Laplacien (courbure)
    laplacian = ndimage.laplace(image)
    im5 = axes[1, 2].imshow(laplacian, cmap='seismic')
    axes[1, 2].set_title('Laplacien (courbure)', fontsize=12, fontweight='bold')
    axes[1, 2].axis('off')
    plt.colorbar(im5, ax=axes[1, 2], fraction=0.046)
    
    plt.suptitle(title, fontsize=16, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()
    
    return {'grad_x': grad_x, 'grad_y': grad_y, 'grad_mag': grad_mag, 
            'grad_dir': grad_dir, 'laplacian': laplacian}


def plot_3d_surface(image, title="Surface 3D de la galaxie", colormap='viridis', 
                    interactive=True, save_path=None):
    """
    Crée une visualisation 3D de l'intensité de la galaxie
    
    Args:
        image (ndarray): Image de la galaxie
        title (str): Titre
        colormap (str): Colormap à utiliser
        interactive (bool): Utiliser Plotly (True) ou matplotlib (False)
        save_path (str): Chemin pour sauvegarder
    """
    if interactive:
        # Version Plotly interactive
        y, x = np.mgrid[0:image.shape[0], 0:image.shape[1]]
        
        fig = go.Figure(data=[go.Surface(
            z=image,
            x=x,
            y=y,
            colorscale=colormap,
            colorbar=dict(title="Intensité", len=0.7)
        )])
        
        fig.update_layout(
            title=dict(text=title, font=dict(size=20, family="Arial Black")),
            scene=dict(
                xaxis_title='X (pixels)',
                yaxis_title='Y (pixels)',
                zaxis_title='Intensité',
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.3)
                ),
                aspectmode='manual',
                aspectratio=dict(x=1, y=1, z=0.5)
            ),
            width=1000,
            height=800,
            template="plotly_dark"
        )
        
        if save_path:
            fig.write_html(save_path)
        
        fig.show()
    else:
        # Version matplotlib
        fig = plt.figure(figsize=(14, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        y, x = np.mgrid[0:image.shape[0]:1, 0:image.shape[1]:1]
        
        # Sous-échantillonner pour la performance
        step = max(1, image.shape[0] // 100)
        x_sub = x[::step, ::step]
        y_sub = y[::step, ::step]
        z_sub = image[::step, ::step]
        
        surf = ax.plot_surface(x_sub, y_sub, z_sub, cmap=colormap,
                              linewidth=0, antialiased=True, alpha=0.9)
        
        ax.set_xlabel('X (pixels)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Y (pixels)', fontsize=12, fontweight='bold')
        ax.set_zlabel('Intensité', fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        
        fig.colorbar(surf, ax=ax, label='Intensité', shrink=0.5, aspect=10)
        
        ax.view_init(elev=30, azim=45)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()


def analyze_bright_regions(image, center, n_regions=5, save_path=None):
    """
    Identifie et analyse les régions les plus brillantes
    
    Args:
        image (ndarray): Image de la galaxie
        center (tuple): Centre de la galaxie (y, x)
        n_regions (int): Nombre de régions à identifier
        save_path (str): Chemin pour sauvegarder
    """
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    
    # Image avec régions marquées
    axes[0].imshow(image, cmap='gray')
    axes[0].set_title('Régions brillantes identifiées', fontsize=14, fontweight='bold')
    axes[0].plot(center[1], center[0], 'r+', markersize=20, markeredgewidth=3, label='Centre')
    
    # Trouver les pics locaux
    from scipy.ndimage import maximum_filter, label
    
    # Appliquer un filtre maximum local
    neighborhood_size = 20
    local_max = maximum_filter(image, size=neighborhood_size) == image
    background = image < np.percentile(image, 75)
    eroded_background = ndimage.binary_erosion(background, 
                                               structure=np.ones((5, 5)))
    detected_peaks = local_max ^ eroded_background
    
    # Étiqueter les régions
    labels, num_objects = label(detected_peaks)
    
    # Obtenir les intensités moyennes de chaque région
    regions_data = []
    for region_label in range(1, min(num_objects + 1, n_regions + 1)):
        mask = labels == region_label
        if np.any(mask):
            coords = np.where(mask)
            y_mean, x_mean = coords[0].mean(), coords[1].mean()
            intensity = image[mask].mean()
            distance = np.sqrt((y_mean - center[0])**2 + (x_mean - center[1])**2)
            regions_data.append({
                'label': region_label,
                'y': y_mean,
                'x': x_mean,
                'intensity': intensity,
                'distance': distance
            })
    
    # Trier par intensité
    regions_data = sorted(regions_data, key=lambda x: x['intensity'], reverse=True)[:n_regions]
    
    # Marquer les régions sur l'image
    colors = plt.cm.rainbow(np.linspace(0, 1, len(regions_data)))
    for i, region in enumerate(regions_data):
        axes[0].plot(region['x'], region['y'], 'o', color=colors[i], 
                    markersize=15, markeredgewidth=2, markeredgecolor='white',
                    label=f"R{i+1}: I={region['intensity']:.0f}")
        axes[0].annotate(f'{i+1}', (region['x'], region['y']), 
                        color='white', fontweight='bold', fontsize=12,
                        ha='center', va='center')
    
    axes[0].legend(fontsize=10, loc='upper right')
    axes[0].set_xlabel('X (pixels)', fontweight='bold')
    axes[0].set_ylabel('Y (pixels)', fontweight='bold')
    
    # Graphique de dispersion: distance vs intensité
    if regions_data:
        distances = [r['distance'] for r in regions_data]
        intensities = [r['intensity'] for r in regions_data]
        
        scatter = axes[1].scatter(distances, intensities, c=range(len(regions_data)), 
                                 cmap='rainbow', s=200, alpha=0.7, 
                                 edgecolors='black', linewidths=2)
        
        for i, region in enumerate(regions_data):
            axes[1].annotate(f'R{i+1}', (region['distance'], region['intensity']),
                           fontsize=11, fontweight='bold', ha='center', va='center')
        
        axes[1].set_xlabel('Distance du centre (pixels)', fontsize=12, fontweight='bold')
        axes[1].set_ylabel('Intensité moyenne', fontsize=12, fontweight='bold')
        axes[1].set_title('Distribution des régions brillantes', fontsize=14, fontweight='bold')
        axes[1].grid(True, alpha=0.3, linestyle='--')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()
    
    return regions_data


def create_multi_colormap_view(image, title="Comparaison de colormaps", save_path=None):
    """
    Affiche l'image avec différents colormaps pour comparaison
    
    Args:
        image (ndarray): Image de la galaxie
        title (str): Titre
        save_path (str): Chemin pour sauvegarder
    """
    cmaps = ['viridis', 'plasma', 'inferno', 'magma', 'cividis', 
             'twilight', 'turbo', 'jet', 'hot', 'cool']
    
    fig, axes = plt.subplots(2, 5, figsize=(20, 8))
    axes = axes.flatten()
    
    for i, cmap in enumerate(cmaps):
        if np.any(image > 0):
            im = axes[i].imshow(image, cmap=cmap, norm=LogNorm(vmin=image[image > 0].min()))
        else:
            im = axes[i].imshow(image, cmap=cmap)
        axes[i].set_title(cmap, fontsize=12, fontweight='bold')
        axes[i].axis('off')
    
    plt.suptitle(title, fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()


def analyze_radial_structure(image, center, n_sectors=8, max_radius=None, save_path=None):
    """
    Analyse la structure radiale de la galaxie par secteurs angulaires
    
    Args:
        image (ndarray): Image de la galaxie
        center (tuple): Centre (y, x)
        n_sectors (int): Nombre de secteurs angulaires
        max_radius (float): Rayon maximum à analyser
        save_path (str): Chemin pour sauvegarder
    """
    if max_radius is None:
        max_radius = min(center[0], center[1], image.shape[0] - center[0], 
                        image.shape[1] - center[1])
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    
    # Créer les coordonnées polaires
    y, x = np.ogrid[:image.shape[0], :image.shape[1]]
    y = y - center[0]
    x = x - center[1]
    r = np.sqrt(x**2 + y**2)
    theta = np.arctan2(y, x)
    
    # Image avec secteurs
    axes[0].imshow(image, cmap='gray')
    axes[0].plot(center[1], center[0], 'r+', markersize=20, markeredgewidth=3)
    
    # Dessiner les secteurs
    sector_angles = np.linspace(-np.pi, np.pi, n_sectors + 1)
    colors = plt.cm.rainbow(np.linspace(0, 1, n_sectors))
    
    sector_intensities = []
    for i in range(n_sectors):
        angle1 = sector_angles[i]
        angle2 = sector_angles[i + 1]
        
        # Masque pour ce secteur
        mask = (theta >= angle1) & (theta < angle2) & (r <= max_radius) & (r > 0)
        
        if np.any(mask):
            mean_intensity = image[mask].mean()
            sector_intensities.append(mean_intensity)
            
            # Dessiner le secteur
            angle_mid = (angle1 + angle2) / 2
            axes[0].plot([center[1], center[1] + max_radius * np.cos(angle_mid)],
                        [center[0], center[0] + max_radius * np.sin(angle_mid)],
                        color=colors[i], linewidth=2, alpha=0.7)
        else:
            sector_intensities.append(0)
    
    axes[0].set_title('Secteurs angulaires', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('X (pixels)', fontweight='bold')
    axes[0].set_ylabel('Y (pixels)', fontweight='bold')
    
    # Diagramme polaire des intensités
    ax_polar = plt.subplot(122, projection='polar')
    theta_plot = (sector_angles[:-1] + sector_angles[1:]) / 2
    bars = ax_polar.bar(theta_plot, sector_intensities, width=2*np.pi/n_sectors, 
                       color=colors, alpha=0.7, edgecolor='black', linewidth=2)
    ax_polar.set_title('Distribution azimutale de l\'intensité', fontsize=14, 
                      fontweight='bold', pad=20)
    ax_polar.set_theta_zero_location('E')
    ax_polar.set_theta_direction(-1)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()
    
    return sector_intensities
