"""
Générateur de rapports HTML professionnels pour l'analyse des galaxies
"""

from datetime import datetime
from pathlib import Path
import numpy as np
import base64
from io import BytesIO
import matplotlib.pyplot as plt


class GalaxyReportGenerator:
    """
    Génère des rapports HTML élégants et professionnels pour les analyses de galaxies
    """
    
    def __init__(self, output_dir="reports"):
        """
        Initialise le générateur de rapports
        
        Args:
            output_dir (str): Répertoire de sortie pour les rapports
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
    def _image_to_base64(self, image):
        """
        Convertit une image numpy en base64 pour l'inclure dans le HTML
        
        Args:
            image (ndarray): Image à convertir
            
        Returns:
            str: Image encodée en base64
        """
        fig, ax = plt.subplots(figsize=(8, 8))
        ax.imshow(image, cmap='inferno')
        ax.axis('off')
        
        buffer = BytesIO()
        plt.savefig(buffer, format='png', bbox_inches='tight', dpi=150)
        plt.close()
        
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.read()).decode()
        return f"data:image/png;base64,{image_base64}"
    
    def _get_html_template(self):
        """
        Retourne le template HTML de base
        
        Returns:
            str: Template HTML
        """
        return """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Rapport d'Analyse de Galaxie</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            color: #333;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .header p {
            font-size: 1.2em;
            opacity: 0.9;
        }
        
        .content {
            padding: 40px;
        }
        
        .section {
            margin-bottom: 40px;
            background: #f8f9fa;
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        .section h2 {
            color: #1e3c72;
            margin-bottom: 20px;
            font-size: 1.8em;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }
        
        .image-container {
            text-align: center;
            margin: 20px 0;
        }
        
        .image-container img {
            max-width: 100%;
            border-radius: 10px;
            box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        
        .stat-card {
            background: white;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            border-left: 5px solid #667eea;
            transition: transform 0.3s ease;
        }
        
        .stat-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        }
        
        .stat-card h3 {
            color: #667eea;
            font-size: 1.1em;
            margin-bottom: 10px;
        }
        
        .stat-card p {
            font-size: 1.8em;
            font-weight: bold;
            color: #1e3c72;
        }
        
        .stat-card .unit {
            font-size: 0.6em;
            color: #666;
            font-weight: normal;
        }
        
        .table-container {
            overflow-x: auto;
            margin-top: 20px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            background: white;
            border-radius: 10px;
            overflow: hidden;
        }
        
        th {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: bold;
        }
        
        td {
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
        }
        
        tr:hover {
            background: #f5f5f5;
        }
        
        .footer {
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #666;
            border-top: 1px solid #ddd;
        }
        
        .highlight {
            background: linear-gradient(120deg, #84fab0 0%, #8fd3f4 100%);
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
        }
        
        .badge {
            display: inline-block;
            padding: 5px 15px;
            background: #667eea;
            color: white;
            border-radius: 20px;
            font-size: 0.9em;
            margin: 5px;
        }
        
        @media print {
            body {
                background: white;
                padding: 0;
            }
            
            .container {
                box-shadow: none;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        {content}
    </div>
</body>
</html>
        """
    
    def generate_report(self, image, mass_results, fit_results=None, 
                       galaxy_name="Galaxie inconnue", output_filename=None):
        """
        Génère un rapport HTML complet
        
        Args:
            image (ndarray): Image de la galaxie
            mass_results (dict): Résultats de masse
            fit_results (dict): Résultats d'ajustement optionnels
            galaxy_name (str): Nom de la galaxie
            output_filename (str): Nom du fichier de sortie (optionnel)
            
        Returns:
            str: Chemin du rapport généré
        """
        # Générer le nom de fichier si non fourni
        if output_filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_filename = f"galaxy_report_{timestamp}.html"
        
        output_path = self.output_dir / output_filename
        
        # Convertir l'image en base64
        image_data = self._image_to_base64(image)
        
        # Construire le contenu HTML
        content = self._build_content(image_data, mass_results, fit_results, galaxy_name)
        
        # Insérer dans le template
        html = self._get_html_template().replace("{content}", content)
        
        # Écrire le fichier
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)
        
        return str(output_path)
    
    def _build_content(self, image_data, mass_results, fit_results, galaxy_name):
        """
        Construit le contenu HTML du rapport
        
        Args:
            image_data (str): Image encodée en base64
            mass_results (dict): Résultats de masse
            fit_results (dict): Résultats d'ajustement
            galaxy_name (str): Nom de la galaxie
            
        Returns:
            str: Contenu HTML
        """
        timestamp = datetime.now().strftime("%d/%m/%Y à %H:%M:%S")
        
        content = f"""
        <div class="header">
            <h1>🌌 Rapport d'Analyse de Galaxie</h1>
            <p>{galaxy_name}</p>
            <p style="font-size: 0.9em; margin-top: 10px;">Généré le {timestamp}</p>
        </div>
        
        <div class="content">
            <!-- Image de la galaxie -->
            <div class="section">
                <h2>📸 Image de la Galaxie</h2>
                <div class="image-container">
                    <img src="{image_data}" alt="Image de la galaxie">
                </div>
            </div>
            
            <!-- Statistiques principales -->
            <div class="section">
                <h2>📊 Statistiques Principales</h2>
                <div class="stats-grid">
                    <div class="stat-card">
                        <h3>⭐ Luminosité</h3>
                        <p>{mass_results['luminosity']:.2e} <span class="unit">L☉</span></p>
                    </div>
                    <div class="stat-card">
                        <h3>⚖️ Ratio M/L</h3>
                        <p>{mass_results['ml_ratio']:.2f}</p>
                    </div>
                    <div class="stat-card">
                        <h3>💫 Masse Stellaire</h3>
                        <p>{mass_results['stellar_mass']:.2e} <span class="unit">M☉</span></p>
                    </div>
                    <div class="stat-card">
                        <h3>🌑 Matière Noire</h3>
                        <p>{mass_results['dark_matter_mass']:.2e} <span class="unit">M☉</span></p>
                    </div>
                    <div class="stat-card">
                        <h3>🌌 Masse Totale</h3>
                        <p>{mass_results['total_mass']:.2e} <span class="unit">M☉</span></p>
                    </div>
                    <div class="stat-card">
                        <h3>📈 log₁₀(M<sub>*</sub>)</h3>
                        <p>{np.log10(mass_results['stellar_mass']):.2f}</p>
                    </div>
                </div>
            </div>
            
            <!-- Analyse détaillée -->
            <div class="section">
                <h2>🔬 Analyse Détaillée</h2>
                <div class="highlight">
                    <h3 style="margin-bottom: 15px;">Composition de la Masse</h3>
                    <p style="font-size: 1.1em; line-height: 1.8;">
                        La galaxie analysée présente une masse stellaire de 
                        <strong>{mass_results['stellar_mass']:.2e} M☉</strong>, 
                        accompagnée d'une composante de matière noire estimée à 
                        <strong>{mass_results['dark_matter_mass']:.2e} M☉</strong>.
                        La matière noire représente 
                        <strong>{100 * mass_results['dark_matter_mass'] / mass_results['total_mass']:.1f}%</strong> 
                        de la masse totale du système.
                    </p>
                </div>
                
                <div class="table-container">
                    <table>
                        <thead>
                            <tr>
                                <th>Paramètre</th>
                                <th>Valeur</th>
                                <th>Description</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td><strong>Luminosité</strong></td>
                                <td>{mass_results['luminosity']:.2e} L☉</td>
                                <td>Luminosité totale de la galaxie</td>
                            </tr>
                            <tr>
                                <td><strong>Ratio Masse/Luminosité</strong></td>
                                <td>{mass_results['ml_ratio']:.2f}</td>
                                <td>Rapport entre masse stellaire et luminosité</td>
                            </tr>
                            <tr>
                                <td><strong>Masse Stellaire</strong></td>
                                <td>{mass_results['stellar_mass']:.2e} M☉</td>
                                <td>Masse totale des étoiles</td>
                            </tr>
                            <tr>
                                <td><strong>Matière Noire</strong></td>
                                <td>{mass_results['dark_matter_mass']:.2e} M☉</td>
                                <td>Masse estimée de matière noire</td>
                            </tr>
                            <tr>
                                <td><strong>Masse Totale</strong></td>
                                <td>{mass_results['total_mass']:.2e} M☉</td>
                                <td>Masse totale du système (stellaire + noire)</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        """
        
        # Ajouter les résultats d'ajustement si disponibles
        if fit_results:
            content += """
            <div class="section">
                <h2>📐 Résultats d'Ajustement</h2>
            """
            
            if 'sersic' in fit_results and 'error' not in fit_results['sersic']:
                sersic = fit_results['sersic']
                content += f"""
                <h3 style="color: #667eea; margin-bottom: 15px;">Profil de Sérsic</h3>
                <div class="stats-grid">
                    <div class="stat-card">
                        <h3>Indice n</h3>
                        <p>{sersic['n']:.2f}</p>
                    </div>
                    <div class="stat-card">
                        <h3>Rayon effectif r<sub>e</sub></h3>
                        <p>{sersic['r_e']:.2f} <span class="unit">pixels</span></p>
                    </div>
                    <div class="stat-card">
                        <h3>R² (qualité d'ajustement)</h3>
                        <p>{sersic['r_squared']:.4f}</p>
                    </div>
                </div>
                <div style="margin-top: 20px;">
                    <span class="badge">n = {sersic['n']:.2f}</span>
                    <span class="badge">r_e = {sersic['r_e']:.2f} px</span>
                    <span class="badge">R² = {sersic['r_squared']:.4f}</span>
                </div>
                """
            
            content += "</div>"
        
        content += """
        </div>
        
        <div class="footer">
            <p><strong>Rapport généré par Galaxy Analysis Tool</strong></p>
            <p style="margin-top: 10px; font-size: 0.9em;">
                © 2026 - Analyse professionnelle de galaxies
            </p>
        </div>
        """
        
        return content
