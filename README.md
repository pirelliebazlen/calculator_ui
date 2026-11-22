# Calculator UI

Une application graphique réalisée avec **Tkinter** utilisant le module externe [`calculator`](https://github.com/fredericgerardhepl/calculator.git).

## Prérequis

* **Python 3.9+** (avec le module standard `tkinter` installé)
* **Git** (nécessaire pour récupérer la dépendance `calculator` directement depuis GitHub)
* **Tkinter** (bibliothèque graphique standard de Python)

### Installer / Vérifier Tkinter selon votre système

Tkinter ne s'installe pas via `pip`. Pour vérifier s'il est déjà disponible sur votre machine :

```bash
python -m tkinter
```
*(Une petite fenêtre de test doit s'ouvrir. Si vous obtenez une erreur `ModuleNotFoundError: No module named 'tkinter'`, suivez les instructions ci-dessous).*

* **Windows** :
  Tkinter est inclus par défaut dans l'installateur officiel de Python. Si ce n'est pas le cas, relancez l'installateur Python, cliquez sur **Modify** et cochez l'option **tcl/tk and IDLE**.

* **Linux (Ubuntu / Debian)** :
  Le paquet est souvent séparé de Python par défaut. Installez-le via `apt` :
  ```bash
  sudo apt update
  sudo apt install python3-tk
  ```
  *(Sous Fedora : `sudo dnf install python3-tkinter` | Sous Arch : `sudo pacman -S tk`)*

* **macOS** :
  * Avec l'installateur officiel depuis [python.org](https://python.org) : Tkinter est inclus par défaut.
* Avec **Homebrew** : installez automatiquement le paquet correspondant à votre version courante de Python :
    ```bash
    brew install python-tk@\$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
    ```

## Installation et lancement

### 1. Créer et activer un environnement virtuel (`venv`)

À la racine du projet :

```bash
# Création de l'environnement virtuel
python -m venv .venv

# Activation sous Linux / macOS :
source .venv/bin/activate

# Activation sous Windows (PowerShell) :
.venv\Scripts\Activate.ps1

# Activation sous Windows (Invite de commandes / CMD) :
.venv\Scripts\activate.bat
```

### 2. Installer les dépendances

Une fois l'environnement virtuel activé, installez le projet et sa dépendance Git (`calculator`) :

```bash
# Si vous utilisez un fichier pyproject.toml :
pip install .
```

### 3. Lancer l'application

```bash
python calculator_ui.py
```

## Mettre à jour le module `calculator`

Si une nouvelle version ou un nouveau tag est poussé sur le dépôt `calculator`, forcez la réinstallation de la dépendance :

```bash
pip install --upgrade --force-reinstall git+https://github.com/fredericgerardhepl/calculator.git
```
