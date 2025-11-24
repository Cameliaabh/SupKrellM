# SupKrellM - Générateur de Rapport Système

## 📋 Vue d'ensemble

**SupKrellM** est un outil Python qui collecte les métriques de votre système Linux et génère un **rapport HTML interactif et visuellement attrayant**. C'est un système de monitoring léger qui fournit une vue d'ensemble complète de l'état de votre machine.

### Objectif principal
Automatiser la collecte d'informations système et les présenter sous forme de rapport web professionnel, facilement lisible et consultable.

---

## 🎯 Fonctionnalités

Le rapport généré affiche :

| Section | Données collectées |
|---------|-------------------|
| **Informations générales** | Date/heure, nom d'hôte, version du noyau, uptime |
| **Mémoire** | Total, utilisée, disponible (en kB) |
| **Réseau** | Interfaces réseau, octets reçus/envoyés |
| **Disques** | Systèmes de fichiers, espace utilisé/libre |
| **Température** | Capteurs thermiques (si disponibles) |
| **Alimentation** | État des batteries/alimentations (si disponibles) |
| **Processus** | Top 20 processus consommant le plus d'énergie |
| **Services Web** | Statut HTTP/HTTPS (statut simplifié pour démo) |

---

## 🛠️ Architecture du projet

### Structure des fichiers

```
SupKrellM/
├── main.py                  # Point d'entrée principal
├── metrics.py               # Collecte des métriques système
├── html_report.py           # Génération du rapport HTML
├── gui.py                   # Réservé pour future interface graphique
├── rapport_supkrellm.html   # Rapport généré (output)
└── README.md                # Cette documentation
```

### Flux de données

```
main.py
  │
  ├─→ metrics.collect_all_metrics()
  │    ├─ Lit /proc/meminfo, /proc/uptime, /proc/version, etc.
  │    ├─ Exécute commandes système (df, ps)
  │    └─ Retourne dictionnaire avec toutes les métriques
  │
  └─→ html_report.generate_html_report(data, output_path)
       ├─ Formate les données dans un template HTML
       ├─ Applique un style CSS dark mode
       └─ Écrit le fichier rapport_supkrellm.html
```

---

## 📦 Composants détaillés

### 1️⃣ **main.py** - Orchestrateur
```python
- Appelle la collecte des métriques
- Lance la génération du rapport HTML
- Affiche un message de confirmation
```
**Rôle** : Point d'entrée unique et clair.

---

### 2️⃣ **metrics.py** - Collecteur de données
Contient 11 fonctions spécialisées :

| Fonction | Source | Description |
|----------|--------|-------------|
| `get_report_datetime()` | `time` | Timestamp du rapport |
| `get_hostname()` | `/proc/sys/kernel/hostname` | Nom de la machine |
| `get_kernel_version()` | `/proc/version` | Version du noyau |
| `get_uptime()` | `/proc/uptime` | Durée d'exécution du système |
| `get_memory_info()` | `/proc/meminfo` | RAM totale, utilisée, disponible |
| `get_network_info()` | `/proc/net/dev` | Stats réseaux par interface |
| `get_disk_info()` | Commande `df` | Occupation disques |
| `get_temperature_info()` | `/sys/class/thermal/` | Capteurs thermiques |
| `get_power_info()` | `/sys/class/power_supply/` | État batterie/alimentation |
| `get_process_list()` | Commande `ps` | Top 20 processus |
| `get_web_services_info()` | Placer. | Statut HTTP/HTTPS |

**Particularités** :
- Gestion d'erreurs avec `try/except` pour chaque fonction
- Accès direct au système de fichiers `/proc` et `/sys` (spécifique Linux)
- Parsing manuel de fichiers texte et sorties commandes

---

### 3️⃣ **html_report.py** - Générateur de rapport
Contient 1 fonction principale : `generate_html_report(data, output_path)`

**Ce qu'il fait** :
1. Reçoit un dictionnaire de métriques
2. Crée un template HTML avec CSS intégré
3. Insère les données dans le template via f-strings
4. Écrit le fichier HTML

**Style du rapport** :
- Dark mode (fond noir `#000`, texte blanc)
- Thème "hacker" / professionnel (accents verts)
- Cards CSS flexbox pour une mise en page responsive
- Design centré et épuré

---

## 🚀 Utilisation

### Installation
```bash
# Cloner ou copier le projet
cd SupKrellM

# Aucune dépendance externe requise
# (utilise uniquement la lib standard Python)
```

### Exécution
```bash
python3 main.py
```

**Output** :
```
Rapport généré : rapport_supkrellm.html
```

### Consultation du rapport
Ouvrez le fichier `rapport_supkrellm.html` dans votre navigateur web.

---

## 💡 Points techniques clés

### Pourquoi cette architecture ?

1. **Modularité** : Chaque module a une responsabilité unique
   - `metrics.py` = collecte
   - `html_report.py` = présentation
   - `main.py` = orchestration

2. **Maintenabilité** : Facile d'ajouter/modifier une métrique
   - Créer une nouvelle fonction dans `metrics.py`
   - L'ajouter au dictionnaire `collect_all_metrics()`
   - Mettre à jour le template HTML

3. **Portabilité** : Compatible avec tout système Linux
   - Repose sur des fichiers système standard
   - Pas de dépendances externes

4. **Performance** : Exécution rapide
   - Lecture directe fichiers (pas de polling lourd)
   - Pas d'API réseau
   - ~100ms pour collecter + générer le rapport

---

## 🔧 Améliorations possibles

| Idée | Bénéfice |
|------|----------|
| Ajouter interface GUI (Tkinter/PyQt) | Facilité d'accès |
| Scheduler automatique (cron / APScheduler) | Rapports périodiques |
| Historique + graphiques (Plotly/Matplotlib) | Tendances dans le temps |
| Export PDF/CSV | Formats alternatifs |
| Alertes (mail/Slack) si seuils dépassés | Monitoring proactif |
| Web interface + API REST | Accès distant |
| Sécurité (authentification) | Déploiement en production |

---

## 📊 Exemple de rapport généré

Le fichier `rapport_supkrellm.html` contient :
- ✅ Informations système complètes
- ✅ Visualisation épurée et professionnelle
- ✅ Responsive (fonctionne sur mobile/desktop)
- ✅ Aucun JavaScript : rapport statique et rapide

---

## ⚙️ Dépendances

**Python** : 3.6+ (utilise f-strings)

**Modules utilisés** :
- `pathlib` (stdlib) - Gestion des chemins
- `subprocess` (stdlib) - Exécution commandes système
- `glob` (stdlib) - Recherche fichiers `/sys`
- `time` (stdlib) - Timestamps

**Rien à installer pip !** 🎉

---

## 🐛 Limitations & Considérations

1. **Système d'exploitation** : Linux uniquement (utilise `/proc` et `/sys`)
2. **Permissions** : Nécessite lecture de `/proc` et `/sys` (généralement ok en user normal)
3. **Services Web** : La vérification HTTP/HTTPS est un placeholder (pas de vraie connexion)
4. **Température** : Dépend des capteurs disponibles (VM peut n'en avoir aucun)
5. **Sécurité** : Le HTML généré ne fait pas d'échappement (risque XSS faible ici, mais à noter)

---

## 📝 Conclusion

**SupKrellM** est un outil de monitoring système **simple, efficace et extensible**. Il démontre :
- ✅ Collecte de données système en Python
- ✅ Génération dynamique de rapports HTML
- ✅ Bonne architecture modulaire
- ✅ Gestion d'erreurs robuste
- ✅ Code lisible et maintenable

Parfait pour un **projet scolaire**, une **démonstration de compétences** ou un **premier outil de monitoring**.

---

## 👤 Auteur
Projet développé dans le cadre d'un projet scolaire.

---

## 📄 Licence
Libre d'utilisation et de modification.
