# Changelog

Tous les changements notables de ce projet seront documentés dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet respecte le [Versioning Sémantique](https://semver.org/lang/fr/).

## [2.0.0] - 2026-02-04

### 🎉 Version Initiale

#### Ajouté
- ✨ Interface CLI élégante avec Rich (couleurs, tableaux, barres de progression)
- 📊 Visualisations interactives avec Plotly et Seaborn
- 📄 Générateur de rapports HTML professionnels
- 🎯 Menu interactif pour une utilisation intuitive
- 🔧 Module de chargement d'images (FITS, JPG, PNG)
- 📸 Analyse photométrique complète
  - Détection automatique du centre de galaxie
  - Calcul du flux total
  - Conversion flux → luminosité
  - Profils de luminosité radiaux
- ⚖️ Estimateur de masse stellaire
  - Support de multiples types de galaxies
  - Ratios M/L configurables
  - Estimation de la matière noire
- 📈 Analyseur de profils de luminosité
  - Ajustement Sérsic
  - Profil exponentiel
  - Profil de de Vaucouleurs
- 🎨 Système de visualisation complet
  - Mode statique (matplotlib)
  - Mode interactif (plotly)
  - Tableaux de bord HTML
- 📝 Génération de rapports HTML élégants
- 📓 Notebook Jupyter d'exemple
- 🧮 Script d'exemple complet avec menu

#### Documentation
- 📖 README complet en français
- 🔬 Documentation des méthodes scientifiques
- 💡 Exemples d'utilisation multiples
- 🛠️ Guide de dépannage
- 📚 Références bibliographiques

#### Fonctionnalités Scientifiques
- Calcul de magnitude absolue et apparente
- Support des bandes photométriques multiples
- Estimation de distance via module de distance
- Calculs de rayon effectif
- Profils de brillance de surface

### Types de Galaxies Supportés
- 🌀 Spirale bleue (M/L = 2.0)
- 🌀 Spirale rouge (M/L = 3.5)
- ⭕ Elliptique (M/L = 5.0)
- 💫 Irrégulière (M/L = 1.5)

### Dépendances
- numpy >= 1.20.0
- scipy >= 1.7.0
- matplotlib >= 3.5.0
- astropy >= 5.0
- Pillow >= 9.0.0
- seaborn >= 0.11.0
- plotly >= 5.0.0
- rich >= 12.0.0

---

## [Futur] - Prévu

### Version 2.1 (Prochaine)
- [ ] Support TIFF et BMP
- [ ] Estimation de l'âge des populations stellaires
- [ ] Détection automatique du type de galaxie
- [ ] API REST

### Version 3.0 (Long terme)
- [ ] Machine Learning pour classification
- [ ] Support UV et IR multi-bandes
- [ ] Interface graphique (PyQt)
- [ ] Base de données intégrée
- [ ] Traitement parallèle

---

## Notes de Version

### [2.0.0] - Points Clés

Cette version initiale représente un outil complet et professionnel pour l'analyse de masse de galaxies. Le projet inclut:

- **Interface utilisateur moderne**: CLI avec Rich pour une expérience utilisateur agréable
- **Visualisations de qualité publication**: Graphiques statiques et interactifs
- **Documentation exhaustive**: README complet, exemples, références scientifiques
- **Flexibilité**: Utilisable en mode interactif, programmatique ou batch
- **Méthodologie scientifique rigoureuse**: Basée sur des publications peer-reviewed

Le projet est prêt pour:
- ✅ Recherche astronomique professionnelle
- ✅ Enseignement universitaire
- ✅ Projets d'étudiants
- ✅ Analyse de données de surveys (SDSS, HST, etc.)

---

*Format du Changelog: [Keep a Changelog](https://keepachangelog.com/)*  
*Versioning: [Semantic Versioning](https://semver.org/)*
