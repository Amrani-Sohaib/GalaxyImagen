# Guide de Contribution à GalaxyImagen

Merci de votre intérêt pour contribuer à GalaxyImagen ! 🌌

## Code de Conduite

En participant à ce projet, vous vous engagez à maintenir un environnement respectueux et inclusif pour tous.

## Comment Contribuer

### Signaler des Bugs 🐛

Si vous trouvez un bug:

1. Vérifiez d'abord si le bug n'a pas déjà été signalé dans les [Issues](https://github.com/Amrani-Sohaib/GalaxyImagen/issues)
2. Si ce n'est pas le cas, créez une nouvelle issue avec:
   - Un titre descriptif clair
   - Une description détaillée du problème
   - Les étapes pour reproduire le bug
   - Votre environnement (OS, version Python, versions des dépendances)
   - Les messages d'erreur complets si applicable
   - Des captures d'écran si pertinent

### Proposer des Fonctionnalités 💡

Pour suggérer une nouvelle fonctionnalité:

1. Ouvrez une issue avec le label `enhancement`
2. Décrivez clairement:
   - Le problème que cette fonctionnalité résout
   - Votre solution proposée
   - Des alternatives que vous avez envisagées
   - Des exemples d'utilisation

### Soumettre des Pull Requests 🔧

1. **Fork** le dépôt
2. **Clonez** votre fork localement:
   ```bash
   git clone https://github.com/VOTRE-USERNAME/GalaxyImagen.git
   cd GalaxyImagen
   ```

3. **Créez une branche** pour votre fonctionnalité:
   ```bash
   git checkout -b feature/ma-fonctionnalite
   ```

4. **Faites vos changements** en suivant les conventions du projet

5. **Testez** vos changements:
   ```bash
   python examples/example_analysis.py
   ```

6. **Committez** avec des messages clairs:
   ```bash
   git commit -m "Add: Description concise du changement"
   ```

7. **Push** vers votre fork:
   ```bash
   git push origin feature/ma-fonctionnalite
   ```

8. Ouvrez une **Pull Request** sur le dépôt principal

## Standards de Code

### Style Python

- Suivez [PEP 8](https://pep8.org/) pour le style de code
- Utilisez des noms de variables descriptifs
- Ajoutez des docstrings pour les fonctions et classes
- Limitez les lignes à 100 caractères maximum

Exemple de docstring:

```python
def calculate_luminosity(flux: float, distance_mpc: float) -> float:
    """
    Calcule la luminosité à partir du flux et de la distance.
    
    Args:
        flux: Flux observé en unités arbitraires
        distance_mpc: Distance en mégaparsecs
        
    Returns:
        Luminosité en unités solaires (L☉)
        
    Raises:
        ValueError: Si flux ou distance sont négatifs
    """
    if flux < 0 or distance_mpc <= 0:
        raise ValueError("Flux et distance doivent être positifs")
    return flux * 4 * np.pi * (distance_mpc * 3.086e22) ** 2
```

### Structure des Commits

Utilisez des préfixes clairs:

- `Add:` Pour ajouter une nouvelle fonctionnalité
- `Fix:` Pour corriger un bug
- `Update:` Pour mettre à jour une fonctionnalité existante
- `Refactor:` Pour restructurer le code sans changer son comportement
- `Docs:` Pour les changements de documentation
- `Style:` Pour les changements de formatage
- `Test:` Pour ajouter ou modifier des tests

### Tests

- Ajoutez des tests pour toute nouvelle fonctionnalité
- Assurez-vous que tous les tests existants passent
- Visez une couverture de code élevée

### Documentation

- Mettez à jour le README.md si nécessaire
- Ajoutez des commentaires pour le code complexe
- Incluez des exemples d'utilisation

## Structure du Projet

```
GalaxyImagen/
├── src/                    # Code source principal
│   ├── image_loader.py     # Chargement d'images
│   ├── photometry.py       # Calculs photométriques
│   ├── mass_calculator.py  # Estimation de masse
│   └── ...
├── examples/               # Scripts d'exemple
├── notebooks/              # Jupyter notebooks
├── tests/                  # Tests unitaires (à créer)
├── requirements.txt        # Dépendances
└── README.md              # Documentation principale
```

## Processus de Review

Toutes les Pull Requests seront reviewées par les mainteneurs. Nous vérifierons:

- ✅ La qualité et la clarté du code
- ✅ Le respect des conventions
- ✅ La présence de tests appropriés
- ✅ La mise à jour de la documentation
- ✅ L'absence de régression

## Priorités de Contribution

Voici quelques domaines où nous accueillons particulièrement les contributions:

### Haute Priorité
- ⭐ Tests unitaires et d'intégration
- ⭐ Amélioration de la documentation
- ⭐ Correction de bugs

### Moyenne Priorité
- 🔸 Support de nouveaux formats d'image
- 🔸 Optimisation des performances
- 🔸 Nouvelles visualisations

### Basse Priorité
- 🔹 Interface graphique (GUI)
- 🔹 Support multi-langue
- 🔹 Intégration avec des services web

## Questions ?

Si vous avez des questions sur le processus de contribution:

1. Consultez d'abord la [documentation](README.md)
2. Cherchez dans les [issues existantes](https://github.com/Amrani-Sohaib/GalaxyImagen/issues)
3. Ouvrez une nouvelle issue avec le label `question`

## Licence

En contribuant, vous acceptez que vos contributions soient sous licence MIT, comme le reste du projet.

---

Merci de contribuer à GalaxyImagen ! 🙏✨
