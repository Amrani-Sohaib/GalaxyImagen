"""
Module pour analyser les profils de luminosité des galaxies
Ajustement de profils de Sérsic, exponentiel, de Vaucouleurs
"""

import numpy as np
from scipy.optimize import curve_fit


def sersic_profile(r, I_e, r_e, n):
    """
    Profil de Sérsic: I(r) = I_e × exp(-b_n × ((r/r_e)^(1/n) - 1))
    
    Args:
        r (array): Rayons
        I_e (float): Intensité au rayon effectif
        r_e (float): Rayon effectif
        n (float): Indice de Sérsic (1=exponentiel, 4=de Vaucouleurs)
        
    Returns:
        array: Intensité en fonction du rayon
    """
    # b_n tel que Γ(2n) = 2γ(2n, b_n)
    # Approximation: b_n ≈ 2n - 1/3 + 4/(405n) + ...
    b_n = 2 * n - 1/3 + 4/(405 * n)
    
    return I_e * np.exp(-b_n * ((r / r_e) ** (1/n) - 1))


def exponential_profile(r, I_0, r_d):
    """
    Profil exponentiel (disque): I(r) = I_0 × exp(-r / r_d)
    Typique pour disques de galaxies spirales
    
    Args:
        r (array): Rayons
        I_0 (float): Intensité centrale
        r_d (float): Longueur d'échelle du disque
        
    Returns:
        array: Intensité en fonction du rayon
    """
    return I_0 * np.exp(-r / r_d)


def de_vaucouleurs_profile(r, I_e, r_e):
    """
    Profil de de Vaucouleurs (n=4): Pour galaxies elliptiques
    I(r) = I_e × exp(-7.67 × ((r/r_e)^(1/4) - 1))
    
    Args:
        r (array): Rayons
        I_e (float): Intensité au rayon effectif
        r_e (float): Rayon effectif
        
    Returns:
        array: Intensité en fonction du rayon
    """
    return sersic_profile(r, I_e, r_e, n=4)


class LuminosityProfileAnalyzer:
    """
    Analyse et ajuste les profils de luminosité des galaxies
    """
    
    def __init__(self, radii, surface_brightness):
        """
        Initialise l'analyseur
        
        Args:
            radii (array): Rayons (pixels ou arcsec)
            surface_brightness (array): Brillance de surface
        """
        self.radii = radii
        self.surface_brightness = surface_brightness
        
        # Filtrer les valeurs invalides
        mask = (surface_brightness > 0) & np.isfinite(surface_brightness)
        self.radii = self.radii[mask]
        self.surface_brightness = self.surface_brightness[mask]
    
    def fit_exponential(self):
        """
        Ajuste un profil exponentiel aux données
        
        Returns:
            dict: Paramètres ajustés et statistiques
        """
        try:
            # Estimation initiale
            I_0_init = self.surface_brightness[0]
            r_d_init = self.radii[len(self.radii) // 2]
            
            popt, pcov = curve_fit(
                exponential_profile,
                self.radii,
                self.surface_brightness,
                p0=[I_0_init, r_d_init],
                maxfev=10000
            )
            
            I_0, r_d = popt
            perr = np.sqrt(np.diag(pcov))
            
            # Calculer R²
            y_pred = exponential_profile(self.radii, I_0, r_d)
            r_squared = self._calculate_r_squared(self.surface_brightness, y_pred)
            
            return {
                'I_0': I_0,
                'r_d': r_d,
                'I_0_err': perr[0],
                'r_d_err': perr[1],
                'r_squared': r_squared,
                'profile_type': 'exponential'
            }
        except Exception as e:
            return {'error': str(e)}
    
    def fit_sersic(self, n_fixed=None):
        """
        Ajuste un profil de Sérsic aux données
        
        Args:
            n_fixed (float): Si fourni, fixe l'indice de Sérsic
            
        Returns:
            dict: Paramètres ajustés et statistiques
        """
        try:
            # Estimation initiale
            I_e_init = np.median(self.surface_brightness)
            r_e_init = np.median(self.radii)
            
            if n_fixed is not None:
                # Ajuster seulement I_e et r_e
                def sersic_fixed_n(r, I_e, r_e):
                    return sersic_profile(r, I_e, r_e, n_fixed)
                
                popt, pcov = curve_fit(
                    sersic_fixed_n,
                    self.radii,
                    self.surface_brightness,
                    p0=[I_e_init, r_e_init],
                    maxfev=10000
                )
                
                I_e, r_e = popt
                n = n_fixed
                perr = np.sqrt(np.diag(pcov))
                errors = {'I_e_err': perr[0], 'r_e_err': perr[1], 'n_err': 0}
            else:
                # Ajuster tous les paramètres
                n_init = 2.0
                popt, pcov = curve_fit(
                    sersic_profile,
                    self.radii,
                    self.surface_brightness,
                    p0=[I_e_init, r_e_init, n_init],
                    bounds=([0, 0, 0.5], [np.inf, np.inf, 10]),
                    maxfev=10000
                )
                
                I_e, r_e, n = popt
                perr = np.sqrt(np.diag(pcov))
                errors = {'I_e_err': perr[0], 'r_e_err': perr[1], 'n_err': perr[2]}
            
            # Calculer R²
            y_pred = sersic_profile(self.radii, I_e, r_e, n)
            r_squared = self._calculate_r_squared(self.surface_brightness, y_pred)
            
            return {
                'I_e': I_e,
                'r_e': r_e,
                'n': n,
                **errors,
                'r_squared': r_squared,
                'profile_type': 'sersic'
            }
        except Exception as e:
            return {'error': str(e)}
    
    def fit_de_vaucouleurs(self):
        """
        Ajuste un profil de de Vaucouleurs (Sérsic n=4)
        
        Returns:
            dict: Paramètres ajustés
        """
        return self.fit_sersic(n_fixed=4)
    
    def compare_profiles(self):
        """
        Compare différents profils et retourne le meilleur
        
        Returns:
            dict: Résultats de tous les ajustements
        """
        results = {
            'exponential': self.fit_exponential(),
            'sersic': self.fit_sersic(),
            'de_vaucouleurs': self.fit_de_vaucouleurs()
        }
        
        # Trouver le meilleur ajustement
        best_profile = None
        best_r_squared = -np.inf
        
        for profile_name, result in results.items():
            if 'error' not in result:
                r_squared = result.get('r_squared', -np.inf)
                if r_squared > best_r_squared:
                    best_r_squared = r_squared
                    best_profile = profile_name
        
        results['best_fit'] = best_profile
        
        return results
    
    def _calculate_r_squared(self, y_true, y_pred):
        """
        Calcule le coefficient de détermination R²
        
        Args:
            y_true (array): Valeurs observées
            y_pred (array): Valeurs prédites
            
        Returns:
            float: R²
        """
        ss_res = np.sum((y_true - y_pred) ** 2)
        ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
        
        if ss_tot == 0:
            return 0
        
        return 1 - (ss_res / ss_tot)
