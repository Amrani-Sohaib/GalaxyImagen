"""
Module pour charger et prétraiter les images de galaxies
Supporte les formats FITS (astronomie) et les images standard (JPG, PNG)
"""

import numpy as np
from astropy.io import fits
from PIL import Image
import os


def load_galaxy_image(filepath):
    """
    Charge une image de galaxie depuis différents formats
    
    Args:
        filepath (str): Chemin vers l'image
        
    Returns:
        tuple: (image_data, header) où image_data est un array numpy
               et header contient les métadonnées (None pour non-FITS)
    """
    ext = os.path.splitext(filepath)[1].lower()
    
    if ext == '.fits' or ext == '.fit':
        return load_fits_image(filepath)
    else:
        return load_standard_image(filepath)


def load_fits_image(filepath):
    """
    Charge une image FITS (format astronomique standard)
    
    Args:
        filepath (str): Chemin vers le fichier FITS
        
    Returns:
        tuple: (image_data, header)
    """
    with fits.open(filepath) as hdul:
        # Prendre la première extension avec données
        for hdu in hdul:
            if hdu.data is not None:
                image_data = hdu.data.astype(float)
                header = hdu.header
                
                # Si l'image a plusieurs dimensions, prendre la première
                if image_data.ndim > 2:
                    image_data = image_data[0]
                
                return image_data, header
    
    raise ValueError(f"Aucune donnée d'image trouvée dans {filepath}")


def load_standard_image(filepath):
    """
    Charge une image standard (JPG, PNG, etc.)
    
    Args:
        filepath (str): Chemin vers l'image
        
    Returns:
        tuple: (image_data, None) - pas de header pour images standard
    """
    img = Image.open(filepath)
    
    # Convertir en niveaux de gris si couleur
    if img.mode != 'L':
        img = img.convert('L')
    
    # Convertir en array numpy et normaliser
    image_data = np.array(img, dtype=float)
    
    return image_data, None


def subtract_background(image, method='median', box_size=50):
    """
    Soustrait le fond de ciel de l'image
    
    Args:
        image (ndarray): Image source
        method (str): Méthode ('median', 'mean', 'mode')
        box_size (int): Taille de la boîte pour estimation locale
        
    Returns:
        ndarray: Image avec fond soustrait
    """
    if method == 'median':
        background = np.median(image)
    elif method == 'mean':
        background = np.mean(image)
    elif method == 'mode':
        # Estimation du mode via histogramme
        hist, bins = np.histogram(image.flatten(), bins=256)
        background = bins[np.argmax(hist)]
    else:
        raise ValueError(f"Méthode inconnue: {method}")
    
    # Soustraire et éviter les valeurs négatives
    image_sub = image - background
    image_sub[image_sub < 0] = 0
    
    return image_sub


def create_circular_mask(shape, center, radius):
    """
    Crée un masque circulaire pour isoler une galaxie
    
    Args:
        shape (tuple): Dimensions de l'image (height, width)
        center (tuple): Centre (y, x) de la galaxie
        radius (float): Rayon en pixels
        
    Returns:
        ndarray: Masque booléen (True à l'intérieur du cercle)
    """
    Y, X = np.ogrid[:shape[0], :shape[1]]
    dist_from_center = np.sqrt((X - center[1])**2 + (Y - center[0])**2)
    mask = dist_from_center <= radius
    
    return mask


def preprocess_image(image, subtract_bg=True, normalize=False):
    """
    Prétraite l'image pour l'analyse
    
    Args:
        image (ndarray): Image source
        subtract_bg (bool): Soustraire le fond
        normalize (bool): Normaliser entre 0 et 1
        
    Returns:
        ndarray: Image prétraitée
    """
    image_proc = image.copy()
    
    if subtract_bg:
        image_proc = subtract_background(image_proc)
    
    if normalize:
        img_min = image_proc.min()
        img_max = image_proc.max()
        if img_max > img_min:
            image_proc = (image_proc - img_min) / (img_max - img_min)
    
    return image_proc


def generate_synthetic_galaxy(size=200, galaxy_type='spiral', noise_level=0.05):
    """
    Génère une image synthétique de galaxie pour les tests
    
    Args:
        size (int): Taille de l'image (pixels)
        galaxy_type (str): Type de galaxie ('spiral' ou 'elliptical')
        noise_level (float): Niveau de bruit (0-1)
        
    Returns:
        ndarray: Image synthétique de galaxie
    """
    # Créer une grille de coordonnées
    y, x = np.ogrid[:size, :size]
    center_y, center_x = size // 2, size // 2
    
    # Distance au centre
    r = np.sqrt((x - center_x)**2 + (y - center_y)**2)
    
    if galaxy_type == 'spiral':
        # Profil exponentiel pour les spirales
        scale_length = size / 8
        intensity = np.exp(-r / scale_length)
        
        # Ajouter des bras spiraux
        theta = np.arctan2(y - center_y, x - center_x)
        spiral_pattern = 0.3 * np.sin(2 * theta + r / 10) + 0.7
        intensity *= spiral_pattern
        
    elif galaxy_type == 'elliptical':
        # Profil de Sérsic n=4 (de Vaucouleurs) pour elliptiques
        r_eff = size / 6
        b_n = 7.67  # pour n=4
        intensity = np.exp(-b_n * ((r / r_eff)**(1/4) - 1))
        
        # Ajouter une ellipticité
        ellipticity = 0.7
        r_elliptical = np.sqrt((x - center_x)**2 + ((y - center_y) / ellipticity)**2)
        intensity = np.exp(-b_n * ((r_elliptical / r_eff)**(1/4) - 1))
    
    else:
        raise ValueError(f"Type de galaxie inconnu: {galaxy_type}")
    
    # Normaliser
    intensity = intensity / intensity.max()
    
    # Ajouter un fond de ciel
    sky_level = 0.1
    intensity += sky_level
    
    # Ajouter du bruit
    if noise_level > 0:
        noise = np.random.normal(0, noise_level, intensity.shape)
        intensity += noise
        intensity = np.clip(intensity, 0, None)
    
    # Mettre à l'échelle pour simuler des counts
    intensity *= 1000
    
    return intensity
