"""
Module pour les calculs photométriques des galaxies
Calcule le flux, la luminosité et les magnitudes
"""

import numpy as np
from scipy import ndimage


class GalaxyPhotometry:
    """
    Classe pour effectuer la photométrie d'une galaxie
    """
    
    def __init__(self, image, distance_mpc=10.0, pixel_scale=0.1):
        """
        Initialise la photométrie
        
        Args:
            image (ndarray): Image de la galaxie (fond déjà soustrait)
            distance_mpc (float): Distance en mégaparsecs
            pixel_scale (float): Échelle en arcsec/pixel
        """
        self.image = image
        self.distance_mpc = distance_mpc
        self.pixel_scale = pixel_scale
        
        # Constantes
        self.pc_to_m = 3.086e16  # parsec en mètres
        self.sun_abs_mag = 4.83  # Magnitude absolue du Soleil (bande V)
        
    def find_galaxy_center(self):
        """
        Trouve le centre de la galaxie (pic de luminosité)
        
        Returns:
            tuple: (y, x) position du centre
        """
        # Appliquer un flou gaussien pour réduire le bruit
        smoothed = ndimage.gaussian_filter(self.image, sigma=2)
        
        # Trouver le maximum
        center = np.unravel_index(np.argmax(smoothed), smoothed.shape)
        
        return center
    
    def calculate_total_flux(self, mask=None):
        """
        Calcule le flux total de la galaxie
        
        Args:
            mask (ndarray): Masque optionnel pour limiter la région
            
        Returns:
            float: Flux total (somme des pixels)
        """
        if mask is not None:
            flux = np.sum(self.image[mask])
        else:
            flux = np.sum(self.image)
        
        return flux
    
    def calculate_aperture_flux(self, center, radius):
        """
        Calcule le flux dans une ouverture circulaire
        
        Args:
            center (tuple): Centre (y, x)
            radius (float): Rayon en pixels
            
        Returns:
            float: Flux dans l'ouverture
        """
        from src.image_loader import create_circular_mask
        
        mask = create_circular_mask(self.image.shape, center, radius)
        flux = self.calculate_total_flux(mask)
        
        return flux
    
    def flux_to_magnitude(self, flux, zero_point=25.0):
        """
        Convertit le flux en magnitude apparente
        
        Args:
            flux (float): Flux mesuré
            zero_point (float): Point zéro photométrique
            
        Returns:
            float: Magnitude apparente
        """
        if flux <= 0:
            return np.inf
        
        magnitude = -2.5 * np.log10(flux) + zero_point
        return magnitude
    
    def apparent_to_absolute_magnitude(self, app_mag):
        """
        Convertit magnitude apparente en magnitude absolue
        
        Args:
            app_mag (float): Magnitude apparente
            
        Returns:
            float: Magnitude absolue
        """
        # Module de distance: m - M = 5 * log10(d) - 5
        distance_modulus = 5 * np.log10(self.distance_mpc * 1e6) - 5
        abs_mag = app_mag - distance_modulus
        
        return abs_mag
    
    def calculate_luminosity(self, abs_mag=None, flux=None, zero_point=25.0):
        """
        Calcule la luminosité en unités solaires
        
        Args:
            abs_mag (float): Magnitude absolue (si connue)
            flux (float): Flux si abs_mag non fournie
            zero_point (float): Point zéro si utilisant le flux
            
        Returns:
            float: Luminosité en unités solaires (L☉)
        """
        if abs_mag is None:
            if flux is None:
                flux = self.calculate_total_flux()
            
            app_mag = self.flux_to_magnitude(flux, zero_point)
            abs_mag = self.apparent_to_absolute_magnitude(app_mag)
        
        # L/L☉ = 10^((M☉ - M) / 2.5)
        luminosity_solar = 10 ** ((self.sun_abs_mag - abs_mag) / 2.5)
        
        return luminosity_solar
    
    def calculate_surface_brightness_profile(self, center, max_radius=None, n_bins=50):
        """
        Calcule le profil de brillance de surface radial
        
        Args:
            center (tuple): Centre de la galaxie (y, x)
            max_radius (float): Rayon maximum (pixels)
            n_bins (int): Nombre de bins radiaux
            
        Returns:
            tuple: (radii, surface_brightness) - rayons et brillance moyenne
        """
        if max_radius is None:
            max_radius = min(self.image.shape) / 2
        
        # Créer grille de distances
        Y, X = np.ogrid[:self.image.shape[0], :self.image.shape[1]]
        distances = np.sqrt((X - center[1])**2 + (Y - center[0])**2)
        
        # Bins radiaux
        radii = np.linspace(0, max_radius, n_bins)
        surface_brightness = np.zeros(n_bins - 1)
        
        for i in range(len(radii) - 1):
            mask = (distances >= radii[i]) & (distances < radii[i + 1])
            if np.any(mask):
                surface_brightness[i] = np.mean(self.image[mask])
        
        # Rayons au centre des bins
        radii_center = (radii[:-1] + radii[1:]) / 2
        
        return radii_center, surface_brightness
    
    def estimate_effective_radius(self, center):
        """
        Estime le rayon effectif (contient 50% de la lumière)
        
        Args:
            center (tuple): Centre de la galaxie
            
        Returns:
            float: Rayon effectif en pixels
        """
        total_flux = self.calculate_total_flux()
        target_flux = total_flux * 0.5
        
        # Recherche dichotomique du rayon
        r_min, r_max = 0, min(self.image.shape) / 2
        
        for _ in range(20):  # 20 itérations suffisent
            r_test = (r_min + r_max) / 2
            flux = self.calculate_aperture_flux(center, r_test)
            
            if flux < target_flux:
                r_min = r_test
            else:
                r_max = r_test
        
        return (r_min + r_max) / 2


# Fonctions wrapper pour faciliter l'utilisation
def find_galaxy_center(image):
    """
    Trouve le centre de la galaxie (wrapper de commodité)
    
    Args:
        image (ndarray): Image de la galaxie
        
    Returns:
        tuple: (y, x) position du centre
    """
    smoothed = ndimage.gaussian_filter(image, sigma=2)
    center = np.unravel_index(np.argmax(smoothed), smoothed.shape)
    return center


def calculate_total_flux(image, center=None, mask=None):
    """
    Calcule le flux total de la galaxie (wrapper de commodité)
    
    Args:
        image (ndarray): Image de la galaxie
        center (tuple): Centre de la galaxie (optionnel, non utilisé pour flux total)
        mask (ndarray): Masque optionnel
        
    Returns:
        float: Flux total
    """
    if mask is not None:
        return np.sum(image[mask])
    return np.sum(image[image > 0])  # Somme des pixels positifs


def calculate_luminosity(flux, distance_mpc, pixel_scale=0.396, zero_point=25.0):
    """
    Calcule la luminosité à partir du flux (wrapper de commodité)
    
    Args:
        flux (float): Flux total mesuré
        distance_mpc (float): Distance en mégaparsecs
        pixel_scale (float): Échelle en arcsec/pixel
        zero_point (float): Point zéro photométrique
        
    Returns:
        float: Luminosité en unités solaires (L☉)
    """
    sun_abs_mag = 4.83
    
    # Flux vers magnitude apparente
    if flux <= 0:
        return 0.0
    
    app_mag = -2.5 * np.log10(flux) + zero_point
    
    # Module de distance
    distance_modulus = 5 * np.log10(distance_mpc * 1e6) - 5
    abs_mag = app_mag - distance_modulus
    
    # Luminosité en unités solaires
    luminosity_solar = 10 ** ((sun_abs_mag - abs_mag) / 2.5)
    
    return luminosity_solar


def calculate_surface_brightness_profile(image, center, max_radius=None, n_bins=50):
    """
    Calcule le profil de brillance de surface radial (wrapper de commodité)
    
    Args:
        image (ndarray): Image de la galaxie
        center (tuple): Centre de la galaxie (y, x)
        max_radius (float): Rayon maximum en pixels
        n_bins (int): Nombre de bins radiaux
        
    Returns:
        tuple: (radii, surface_brightness)
    """
    if max_radius is None:
        max_radius = min(image.shape) / 2
    
    # Créer grille de distances
    Y, X = np.ogrid[:image.shape[0], :image.shape[1]]
    distances = np.sqrt((X - center[1])**2 + (Y - center[0])**2)
    
    # Bins radiaux
    radii = np.linspace(0, max_radius, n_bins)
    surface_brightness = np.zeros(n_bins - 1)
    
    for i in range(len(radii) - 1):
        mask = (distances >= radii[i]) & (distances < radii[i + 1])
        if np.any(mask):
            surface_brightness[i] = np.mean(image[mask])
    
    # Rayons au centre des bins
    radii_center = (radii[:-1] + radii[1:]) / 2
    
    return radii_center, surface_brightness
