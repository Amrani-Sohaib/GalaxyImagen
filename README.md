# 🌌 Galaxy Analysis Tool - Analyse Professionnelle de Masse Stellaire

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)
[![GitHub stars](https://img.shields.io/github/stars/Amrani-Sohaib/GalaxyImagen.svg)](https://github.com/Amrani-Sohaib/GalaxyImagen/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/Amrani-Sohaib/GalaxyImagen.svg)](https://github.com/Amrani-Sohaib/GalaxyImagen/issues)
[![GitHub forks](https://img.shields.io/github/forks/Amrani-Sohaib/GalaxyImagen.svg)](https://github.com/Amrani-Sohaib/GalaxyImagen/network)

**Outil Python professionnel pour l'estimation de masse des galaxies via l'analyse de luminosité**

[Installation](#installation) • [Utilisation](#utilisation-rapide) • [Fonctionnalités](#fonctionnalités) • [Documentation](#documentation-détaillée)

</div>

---

## ✨ Nouveautés v2.0

- 🎨 **Interface CLI élégante** avec Rich (couleurs, tableaux, barres de progression)
- 📊 **Visualisations interactives** avec Plotly et Seaborn
- 📄 **Rapports HTML professionnels** générés automatiquement
- 🎯 **Menu interactif** pour une utilisation intuitive
- 🚀 **Performance optimisée** et code modernisé
- 📈 **Tableaux de bord interactifs** en temps réel

## 🎯 Fonctionnalités Principales

### Analyse Complète
- ✅ Chargement d'images astronomiques (FITS, JPG, PNG)
- ✅ Prétraitement automatique (soustraction du fond, normalisation)
- ✅ Photométrie avancée (flux, luminosité, rayons effectifs)
- ✅ Profils de luminosité radiaux (ajustements Sérsic, exponentiel)
- ✅ Estimation de masse stellaire et matière noire
- ✅ Calcul de magnitudes absolues et apparentes

### Visualisations Professionnelles
- 📊 **Graphiques statiques** haute résolution (matplotlib + seaborn)
- 🔄 **Visualisations interactives** (plotly) avec zoom et exploration
- 🎨 **Rapports HTML élégants** avec design moderne
- 📈 **Tableaux de bord complets** avec toutes les métriques

### Interface Utilisateur
- 💻 **CLI interactif** avec menus guidés
- 🎯 **Mode batch** pour traitement automatisé
- 📝 **Rapports exportables** en HTML
- ⚡ **Feedback en temps réel** avec barres de progression

## 📋 Prérequis

### Système d'Exploitation
- ✅ Windows 10/11
- ✅ macOS 10.14+
- ✅ Linux (Ubuntu 18.04+, Debian, Fedora, etc.)

### Python
- **Version minimale**: Python 3.8
- **Versions recommandées**: Python 3.9, 3.10, 3.11
- **Testé avec**: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13

### Gestionnaires de Paquets
- pip (inclus avec Python)
- Optionnel: conda/miniconda pour environnements isolés

### Espace Disque
- Minimum: 200 MB (installation + dépendances)
- Recommandé: 1 GB+ (pour données et rapports)

## 🚀 Installation

```bash
# Cloner le dépôt
git clone https://github.com/Amrani-Sohaib/GalaxyImagen.git
cd GalaxyImagen

# Installer les dépendances
pip install -r requirements.txt
```

## ⚡ Utilisation Rapide

### Mode Interactif (Recommandé)

```bash
python examples/example_analysis.py
```

Un menu interactif s'affiche avec les options suivantes:
1. 🌀 Analyser une galaxie spirale synthétique
2. ⭕ Analyser une galaxie elliptique synthétique  
3. 📁 Analyser votre propre image
4. 🎨 Démo complète avec visualisations interactives
5. 🚪 Quitter

### Mode Programmatique

```python
from src.image_loader import load_galaxy_image, preprocess_image
from src.mass_calculator import GalaxyMassEstimator
from visualize import create_interactive_dashboard
from report_generator import GalaxyReportGenerator

# 1. Charger et prétraiter l'image
image, header = load_galaxy_image('data/raw/galaxy.fits')
image_processed = preprocess_image(image, subtract_bg=True)

# 2. Estimer la masse
estimator = GalaxyMassEstimator(
    image_processed, 
    distance_mpc=15.0,
    galaxy_type='spiral_blue'
)
mass_results = estimator.calculate_total_mass(include_dark_matter=True)

print(f"Masse stellaire: {mass_results['stellar_mass']:.2e} M☉")
print(f"Matière noire: {mass_results['dark_matter_mass']:.2e} M☉")
print(f"Masse totale: {mass_results['total_mass']:.2e} M☉")

# 3. Générer des visualisations interactives
create_interactive_dashboard(
    image_processed, 
    mass_results,
    save_path="galaxy_dashboard.html"
)

# 4. Créer un rapport HTML professionnel
report_gen = GalaxyReportGenerator(output_dir="reports")
report_path = report_gen.generate_report(
    image_processed,
    mass_results,
    galaxy_name="Ma Galaxie"
)
print(f"Rapport généré: {report_path}")
```

## 📁 Structure du Projet

```
new-project/
├── 📄 README.md                    # Ce fichier
├── 📋 requirements.txt             # Dépendances Python
├── 📂 data/
│   ├── raw/                        # Images brutes
│   └── processed/                  # Données traitées
├── 📂 src/                         # Code source principal
│   ├── image_loader.py             # Chargement d'images FITS/standard
│   ├── photometry.py               # Calculs photométriques avancés
│   ├── mass_calculator.py          # Estimation de masse stellaire
│   ├── luminosity_profile.py       # Profils de luminosité (Sérsic, etc.)
│   ├── visualize.py                # Visualisations (matplotlib, plotly, seaborn)
│   ├── report_generator.py         # Générateur de rapports HTML
│   └── cli_interface.py            # Interface CLI avec Rich
├── 📂 examples/
│   └── example_analysis.py         # Application complète avec menu interactif
├── 📂 notebooks/
│   └── analysis.ipynb              # Notebook Jupyter (legacy)
└── 📂 reports/                     # Rapports HTML générés
```

## 📚 Documentation Détaillée

### Modules Principaux

#### 🔧 `image_loader.py`
Gestion des images astronomiques:
- `load_galaxy_image()`: Charge FITS, JPG, PNG avec métadonnées
- `preprocess_image()`: Soustraction du fond, normalisation, filtrage

#### 📸 `photometry.py`
Analyse photométrique avancée:
- `find_galaxy_center()`: Détection automatique du centre
- `calculate_total_flux()`: Extraction du flux total
- `calculate_luminosity()`: Conversion flux → luminosité
- `calculate_surface_brightness_profile()`: Profils radiaux

#### ⚖️ `mass_calculator.py`
Estimation de masse:
- `calculate_stellar_mass()`: Masse stellaire via M/L
- `calculate_dark_matter_mass()`: Estimation matière noire
- `calculate_total_mass()`: Masse dynamique totale
- Support de multiples types de galaxies

#### 📈 `luminosity_profile.py`
Ajustements de profils:
- Profil de Sérsic (généraliste)
- Profil exponentiel (disques)
- Profil de de Vaucouleurs (elliptiques)
- Calculs de R² et paramètres optimaux

#### 🎨 `visualize.py`
Visualisations professionnelles:
- Mode statique (matplotlib + seaborn)
- Mode interactif (plotly)
- Tableaux de bord complets
- Export haute résolution

#### 📄 `report_generator.py`
Rapports HTML élégants:
- Design moderne et responsive
- Graphiques intégrés en base64
- Tables statistiques détaillées
- Prêt pour l'impression

## 🔬 Méthodes Scientifiques

### Relation Masse-Luminosité

La masse stellaire est estimée via la relation empirique:

```
M* = L × (M/L)
```

Où:
- **M*** : Masse stellaire (M☉)
- **L** : Luminosité bolométrique (L☉)
- **M/L** : Ratio masse-luminosité (dépend du type de galaxie)

#### Ratios M/L par Type de Galaxie

| Type | M/L (B-band) | Description |
|------|--------------|-------------|
| Spirale bleue | 2.0 | Jeunes étoiles, formation active |
| Spirale rouge | 3.5 | Population mixte |
| Elliptique | 5.0 | Vieilles étoiles rouges |
| Irrégulière | 1.5 | Formation stellaire intense |

### Profil de Sérsic

Le profil de Sérsic décrit la distribution de lumière:

```
I(r) = I_e × exp(-b_n × [(r/r_e)^(1/n) - 1])
```

Où:
- **I(r)** : Intensité au rayon r
- **I_e** : Intensité au rayon effectif
- **r_e** : Rayon effectif (contient 50% de la lumière)
- **n** : Indice de Sérsic (forme du profil)

**Valeurs typiques de n:**
- n ≈ 1 : Disque exponentiel (spirales)
- n ≈ 4 : Profil de de Vaucouleurs (elliptiques massives)
- n = 0.5-2 : Galaxies naines

### Estimation de la Matière Noire

La matière noire est estimée via:

```
M_dark = f_dark × M_stellar
```

Avec **f_dark** variant selon le type:
- Spirales: 5-10× la masse stellaire
- Elliptiques: 3-5× la masse stellaire
- Naines: 10-100× la masse stellaire

## 📊 Exemples de Sortie

### 1. Analyse Console (Rich)

```
╔═══════════════════════════════════════════╗
║   🌌 GALAXY ANALYSIS TOOL 🌌              ║
╚═══════════════════════════════════════════╝

✅ Image chargée: galaxy.fits
✅ Fond de ciel soustrait

📊 Résultats Photométriques
┌─────────────────┬─────────────────────┐
│ Paramètre       │ Valeur              │
├─────────────────┼─────────────────────┤
│ Centre (y, x)   │ 100.5, 98.3 pixels  │
│ Flux total      │ 1.23e+06            │
│ Luminosité      │ 2.45e+10 L☉         │
│ Rayon effectif  │ 35.2 pixels         │
└─────────────────┴─────────────────────┘

⭐ Résultats de Masse
┌─────────────────────┬──────────────────┬─────────────────┐
│ Composante          │ Valeur           │ log₁₀(M/M☉)    │
├─────────────────────┼──────────────────┼─────────────────┤
│ 💫 Luminosité       │ 2.45e+10 L☉      │ 10.39           │
│ ⚖️  Ratio M/L       │ 2.00             │ —               │
│ ⭐ Masse stellaire  │ 4.90e+10 M☉      │ 10.69           │
│ 🌑 Matière noire    │ 2.45e+11 M☉      │ 11.39           │
│ 🌌 Masse TOTALE     │ 2.94e+11 M☉      │ 11.47           │
└─────────────────────┴──────────────────┴─────────────────┘

✨ ANALYSE TERMINÉE AVEC SUCCÈS ✨
```

### 2. Visualisations Générées

- **Image de la galaxie** (échelles linéaire et log)
- **Profil de luminosité radial** avec ajustements
- **Graphiques de masse** (barres et camembert)
- **Tableau de bord interactif HTML** complet

### 3. Rapport HTML

Un fichier HTML élégant contenant:
- ✅ Image de la galaxie en haute résolution
- ✅ Statistiques complètes dans des cartes stylisées
- ✅ Tableaux détaillés des paramètres
- ✅ Design moderne et professionnel
- ✅ Exportable et partageable

## 🛠️ Technologies Utilisées

| Catégorie | Bibliothèques |
|-----------|---------------|
| **Calcul scientifique** | NumPy, SciPy |
| **Images astronomiques** | Astropy, PIL |
| **Visualisation statique** | Matplotlib, Seaborn |
| **Visualisation interactive** | Plotly |
| **Interface CLI** | Rich |
| **Rapports** | HTML/CSS personnalisé |

## 🎯 Cas d'Usage

### Recherche Astronomique
- ✅ Estimation rapide de masses pour catalogues
- ✅ Comparaison de populations de galaxies
- ✅ Vérification de simulations cosmologiques

### Éducation
- ✅ Démonstrations interactives en cours
- ✅ Projets d'étudiants en astrophysique
- ✅ Visualisations pédagogiques

### Analyse de Données
- ✅ Traitement batch de surveys (SDSS, HST)
- ✅ Pipeline automatisé d'analyse
- ✅ Génération de rapports pour publications

## ⚙️ Configuration Avancée

### Personnalisation des Ratios M/L

```python
from src.mass_calculator import GalaxyMassEstimator

# Définir votre propre ratio
estimator = GalaxyMassEstimator(image, distance_mpc=15.0)
estimator.ml_ratio = 2.5  # Ratio personnalisé

mass = estimator.calculate_stellar_mass()
```

### Ajustement de Profils Personnalisés

```python
from src.luminosity_profile import LuminosityProfileAnalyzer

analyzer = LuminosityProfileAnalyzer(radii, surface_brightness)

# Ajuster uniquement Sérsic
fit = analyzer.fit_sersic_profile()
print(f"n = {fit['n']:.2f}, r_e = {fit['r_e']:.2f}")
```

### Export Personnalisé

```python
from src.visualize import plot_luminosity_profile

# Sauvegarder en haute résolution
plot_luminosity_profile(
    radii, sb, fit_results,
    interactive=False,
    save_path="profile_hires.png"  # 300 DPI automatique
)
```

## 🔍 Dépannage

### Problème: "ModuleNotFoundError"
**Solution**: Vérifiez l'installation des dépendances
```bash
pip install -r requirements.txt --upgrade
```

### Problème: Erreur lors du chargement FITS
**Solution**: Installez astropy correctement
```bash
pip install astropy --upgrade
```

### Problème: Visualisations interactives ne s'affichent pas
**Solution**: Vérifiez plotly et le navigateur
```bash
pip install plotly kaleido --upgrade
```

## ❓ FAQ (Questions Fréquentes)

**Q: Quels formats d'image sont supportés?**  
A: FITS (astronomique), JPEG, PNG. Les fichiers FITS conservent les métadonnées astronomiques.

**Q: Puis-je analyser mes propres images de galaxies?**  
A: Oui! Utilisez l'option 3 du menu interactif ou chargez directement avec `load_galaxy_image()`.

**Q: Les estimations de masse sont-elles précises?**  
A: Les estimations sont basées sur des méthodes standard (M/L ratios). L'incertitude typique est de ±30-50% selon la qualité des données.

**Q: Puis-je utiliser ce projet pour des publications scientifiques?**  
A: Oui! N'oubliez pas de citer le projet (voir section Citation) et de valider les résultats de manière indépendante.

**Q: Le projet fonctionne-t-il avec des images couleur?**  
A: Oui, mais elles seront converties en niveaux de gris pour l'analyse photométrique.

**Q: Comment choisir le bon type de galaxie?**  
A: Les types disponibles sont: `spiral_blue`, `spiral_red`, `elliptical`, `irregular`. Si incertain, utilisez `spiral_blue` comme valeur par défaut.

## 🧪 Tests

Pour exécuter les tests (si disponibles):

```bash
# Installation des dépendances de test
pip install pytest pytest-cov

# Exécution des tests
pytest tests/ -v

# Avec couverture de code
pytest tests/ --cov=src --cov-report=html
```

## 📖 Références

### Publications Scientifiques
- **Bell & de Jong (2001)** - "Stellar Mass-to-Light Ratios"
- **Sérsic (1963)** - "Influence of the atmospheric and instrumental dispersion"
- **Graham & Driver (2005)** - "The Sérsic profile in astronomy"
- **Blanton & Roweis (2007)** - "K-Corrections and Filter Transformations"

### Sources de Données
- **SDSS** - Sloan Digital Sky Survey
- **HST** - Hubble Space Telescope
- **ESA Gaia** - Photométrie stellaire précise

## �️ Roadmap

### Version 2.1 (À venir)
- [ ] Support des formats d'image supplémentaires (TIFF, BMP)
- [ ] Estimation de l'âge des populations stellaires
- [ ] Détection automatique du type de galaxie
- [ ] API REST pour analyse à distance

### Version 3.0 (Futur)
- [ ] Machine Learning pour classification automatique
- [ ] Support multi-longueur d'onde (UV, IR)
- [ ] Interface graphique (GUI) avec PyQt
- [ ] Base de données intégrée pour stocker les résultats
- [ ] Support de traitement parallèle (multiprocessing)

## 📖 Citation

Si vous utilisez ce projet dans vos recherches, veuillez le citer comme suit:

```bibtex
@software{galaxyimagen2026,
  author = {Amrani, Sohaib},
  title = {GalaxyImagen: Professional Galaxy Mass Analysis Tool},
  year = {2026},
  url = {https://github.com/Amrani-Sohaib/GalaxyImagen}
}
```

## 👥 Auteurs

**Sohaib Amrani** - *Développeur principal* - [@Amrani-Sohaib](https://github.com/Amrani-Sohaib)

## 🙏 Remerciements

- La communauté Astropy pour leurs excellents outils
- Les contributeurs de matplotlib, plotly et seaborn
- La communauté astronomique open-source

## �📝 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 👨‍💻 Contribution

Les contributions sont les bienvenues! Pour contribuer:

1. **Fork** le projet
2. Créez votre branche de fonctionnalité (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une **Pull Request**

### Guidelines de Contribution

- Suivez le style de code existant
- Ajoutez des tests pour les nouvelles fonctionnalités
- Mettez à jour la documentation si nécessaire
- Assurez-vous que tous les tests passent avant de soumettre
- Décrivez clairement les changements dans votre PR

### Types de Contributions

- 🐛 **Bug reports** - Signalez les problèmes trouvés
- 💡 **Feature requests** - Proposez de nouvelles idées
- 📖 **Documentation** - Améliorez ou corrigez la doc
- 🔧 **Code** - Soumettez des corrections ou nouvelles fonctionnalités
- 🎨 **Design** - Améliorez l'interface utilisateur

## 📧 Contact

Pour toute question ou suggestion, n'hésitez pas à ouvrir une issue sur GitHub.

---

<div align="center">

**🌌 Fait avec ❤️ pour l'astronomie 🔭**

⭐ Si ce projet vous est utile, n'oubliez pas de lui donner une étoile! ⭐

</div>
