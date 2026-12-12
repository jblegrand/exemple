# ADR-001 : Stack Technique Python pour File Sorter

- **Statut :** Accepté

- **Type de décision :** Two-way door (réversible)

- **Contexte :** 
  Le projet "File Sorter" est un outil CLI de tri de fichiers. D'après le fichier `docs/CODING_STANDARDS.md`, le projet exige un typage fort, une séparation stricte entre la logique métier pure et les I/O, une gestion explicite des erreurs et des garde-fous déterministes (TDD, linters). Il est nécessaire de choisir une stack Python garantissant ces critères de qualité.

- **Existant étudié :**
  1. **Interface CLI :**
     - *argparse* : Built-in, pas de dépendances. Très verbeux et non conçu autour des annotations de type (type hints).
     - *click* : Robuste et très populaire, mais s'appuie massivement sur des décorateurs qui masquent souvent le typage natif des fonctions.
     - *typer* : S'appuie sur `click` et les type hints de Python. Permet de générer des CLI directement à partir d'annotations de types.
  2. **Garde-fous (Linting & Formatage) :**
     - *flake8 + black + isort* : Stack classique, éprouvée mais lente, nécessitant la coordination de trois outils distincts.
     - *ruff* : Outil tout-en-un écrit en Rust, remplaçant la majorité des linters et formatters classiques. Extrêmement rapide avec des configurations par défaut excellentes.
  3. **Tests (TDD) :**
     - *unittest* : Built-in, complet mais verbeux (style xUnit classique).
     - *pytest* : Standard absolu de l'industrie, syntaxe concise (assertions simples), support complet pour le mocking et la couverture de code (`pytest-mock`, `pytest-cov`).

- **Décision :** 
  - **Langage :** Python 3.10+ (pour bénéficier des syntaxes de typage modernes).
  - **CLI :** `typer`, qui assure l'adéquation parfaite avec le besoin de *typage fort obligatoire* sur les points d'entrée publics.
  - **Qualité de code :** `ruff` pour le formattage/linting et `mypy` pour la vérification stricte des types.
  - **Tests :** `pytest` en TDD strict (Red -> Green -> Refactor).
  - **Architecture logicielle :** Utilisation d'une architecture type Ports et Adaptateurs. La logique de tri (pure : *quel fichier va dans quel dossier* et *comment renommer en cas de conflit*) sera isolée et testée sans aucune dépendance au système de fichiers (ni `os` ni `shutil`). Les I/O seront repoussés dans des modules adaptateurs.

- **Conséquences :** 
  - Dépendances à ajouter dans un gestionnaire de paquets (`pyproject.toml`) : `typer`, `pytest`, `ruff`, `mypy`.
  - La structure des dossiers devra séparer physiquement la logique métier (`core/`) des adaptateurs d'infrastructure (`adapters/`).
