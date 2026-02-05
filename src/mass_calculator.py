"""
Module pour calculer la masse stellaire des galaxies
Utilise la relation masse-luminosité et différents modèles
"""

import numpy as np


class GalaxyMassEstimator:
    """
    Estime la masse stellaire d'une galaxie via sa luminosité
    """
    
    # Ratios masse-luminosité typiques (en Mo/Lo)
    # Source: Bell & de Jong (2001)
    ML_RATIOS = {
        'spiral_blue': 1.5,      # Galaxie spirale, bleue (jeunes étoiles)
        'spiral_red': 3.0,       # Galaxie spirale, rouge (vieilles étoiles)
        'elliptical': 5.0,       # Galaxie elliptique
        'irregular': 1.0,        # Galaxie irrégulière
        'lenticular': 4.0,       # Galaxie lenticulaire
        'generic': 2.0           # Valeur générique
    }
    
    def __init__(self, image, distance_mpc=10.0, pixel_scale=0.1, galaxy_type='generic'):
        """
        Initialise l'estimateur de masse
        
        Args:
            image (ndarray): Image de la galaxie
            distance_mpc (float): Distance en mégaparsecs
            pixel_scale (float): Échelle en arcsec/pixel
            galaxy_type (str): Type de galaxie (voir ML_RATIOS)
        """
        from src.photometry import GalaxyPhotometry
        
        self.photometry = GalaxyPhotometry(image, distance_mpc, pixel_scale)
        self.galaxy_type = galaxy_type
        self.ml_ratio = self.ML_RATIOS.get(galaxy_type, self.ML_RATIOS['generic'])
        
        # Constantes physiques
        self.solar_mass = 1.989e30  # kg
        self.solar_luminosity = 3.828e26  # W
    
    def calculate_stellar_mass(self, luminosity=None):
        """
        Calcule la masse stellaire totale
        
        Args:
            luminosity (float): Luminosité en L☉ (calculée si None)
            
        Returns:
            float: Masse stellaire en M☉
        """
        if luminosity is None:
            luminosity = self.photometry.calculate_luminosity()
        
        # M* = L × (M/L)
        stellar_mass = luminosity * self.ml_ratio
        
        return stellar_mass
    
    def calculate_stellar_mass_color(self, color_index):
        """
        Calcule la masse en utilisant l'indice de couleur
        Plus précis si on a des observations multi-bandes
        
        Args:
            color_index (float): Indice de couleur (ex: B-V, g-r)
            
        Returns:
            float: Masse stellaire en M☉
        """
        # Relation empirique de Bell & de Jong (2001)
        # log10(M/L) = a + b × color
        # Coefficients pour B-V (bande optique)
        a, b = -0.942, 1.737
        
        log_ml_ratio = a + b * color_index
        ml_ratio = 10 ** log_ml_ratio
        
        luminosity = self.photometry.calculate_luminosity()
        stellar_mass = luminosity * ml_ratio
        
        return stellar_mass
    
    def estimate_dark_matter_mass(self, stellar_mass=None, fraction=0.85):
        """
        Estime la masse de matière noire
        Basé sur fraction typique matière noire / matière totale
        
        Args:
            stellar_mass (float): Masse stellaire en M☉
            fraction (float): Fraction de matière noire (défaut 85%)
            
        Returns:
            float: Masse de matière noire en M☉
        """
        if stellar_mass is None:
            stellar_mass = self.calculate_stellar_mass()
        
        # M_dark = M_stellar × (f_dark / f_stellar)
        dark_matter_mass = stellar_mass * (fraction / (1 - fraction))
        
        return dark_matter_mass
    
    def calculate_total_mass(self, include_dark_matter=True):
        """
        Calcule la masse totale (stellaire + matière noire)
        
        Args:
            include_dark_matter (bool): Inclure la matière noire
            
        Returns:
            dict: Masses stellaire, matière noire et totale en M☉
        """
        stellar_mass = self.calculate_stellar_mass()
        
        if include_dark_matter:
            dark_matter_mass = self.estimate_dark_matter_mass(stellar_mass)
            total_mass = stellar_mass + dark_matter_mass
        else:
            dark_matter_mass = 0
            total_mass = stellar_mass
        
        return {
            'stellar_mass': stellar_mass,
            'dark_matter_mass': dark_matter_mass,
            'total_mass': total_mass,
            'ml_ratio': self.ml_ratio,
            'luminosity': self.photometry.calculate_luminosity()
        }
    
    def mass_from_velocity_dispersion(self, velocity_dispersion_km_s, effective_radius_kpc):
        """
        Calcule la masse dynamique via le théorème du viriel
        Pour galaxies elliptiques principalement
        
        Args:
            velocity_dispersion_km_s (float): Dispersion de vitesse (km/s)
            effective_radius_kpc (float): Rayon effectif (kiloparsecs)
            
        Returns:
            float: Masse dynamique en M☉
        """
        # M = k × σ² × R_e / G
        # k ≈ 5 pour galaxies elliptiques
        k = 5
        G = 6.674e-11  # m³/kg/s²
        
        # Conversions
        sigma_m_s = velocity_dispersion_km_s * 1000
        r_e_m = effective_radius_kpc * 3.086e19  # kpc vers mètres
        
        mass_kg = k * (sigma_m_s ** 2) * r_e_m / G
        mass_solar = mass_kg / self.solar_mass
        
        return mass_solar
    
    def stellar_mass_to_physical_units(self, stellar_mass_solar):
        """
        Convertit la masse stellaire en différentes unités
        
        Args:
            stellar_mass_solar (float): Masse en M☉
            
        Returns:
            dict: Masse en différentes unités
        """
        mass_kg = stellar_mass_solar * self.solar_mass
        
        return {
            'solar_masses': stellar_mass_solar,
            'kilograms': mass_kg,
            'log10_solar_masses': np.log10(stellar_mass_solar),
            'scientific_notation': f"{stellar_mass_solar:.2e} M☉"
        }
