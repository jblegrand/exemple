# File Sorter

Outil CLI en Python permettant de trier automatiquement les fichiers d'un repertoire dans des sous-dossiers correspondants a leurs extensions, selon un fichier de configuration defini.

Ce projet suit une approche **TDD stricte**, avec un typage fort et une separation nette entre la logique metier pure et les I/O (Architecture Hexagonale / Ports & Adaptateurs), conformement aux standards techniques (\docs/CODING_STANDARDS.md\).

## Stack technique retenue (Voir \docs/adr/001-stack-technique-file-sorter.md\)

- **Langage** : Python 3.10+
- **CLI** : [Typer](https://typer.tiangolo.com/) (Typage fort et concision)
- **Tests** : [Pytest](https://pytest.org) + \pytest-mock\ + \pytest-cov- **Linting & Formatage** : [Ruff](https://astral.sh/ruff)
- **Verification de type** : [Mypy](https://mypy.readthedocs.io/en/stable/)

## Architecture Cible

L'architecture isole strictement la logique decisionnelle du systeme de fichiers :

\.
├── docs/
│   ├── adr/                      # Architecture Decision Records
│   └── specs/                    # Specifications fonctionnelles
├── src/
│   └── file_sorter/
│       ├── core/                 # LOGIQUE PURE (I/O Free, 100% testable unitairement)
│       │   ├── models.py         # Dataclasses (FileItem, ConfigRule)
│       │   └── sorter.py         # Moteur de tri (genere les actions de deplacement)
│       └── adapters/             # ADAPTATEURS (I/O : FS, CLI, Config)
│           ├── cli.py            # Point d'entree Typer
│           ├── config_parser.py  # Lecture et parsing du JSON de config
│           └── fs.py             # Appels reels a os et shutil
├── tests/
│   ├── core/                     # Tests unitaires purs (sans mock I/O, ultra rapides)
│   └── adapters/                 # Tests d'integration des adaptateurs (avec pytest-mock)
├── pyproject.toml                # Configuration du projet (Ruff, Mypy, dependances)
└── README.md
\
## Plan de Developpement (Tickets)

Le developpement suivra la decoupe des tickets specifiee dans \docs/specs/file-sorter.md\ :

1. **Ticket 1 - Initialisation du projet** : Mise en place de \pyproject.toml\, l'arborescence de base, des gardes-fous (uff\, \mypy\, \pytest\) et le squelette du CLI avec \	yper\.
2. **Ticket 2 - Lecteur de configuration** : Developpement (en TDD) de l'adaptateur de lecture JSON (\config_parser.py\).
3. **Ticket 3 - Moteur d'analyse (Core)** : Developpement de la logique pure (\sorter.py\).
4. **Ticket 4 - Moteur de deplacement et resolution de conflits** : Ajout de la logique de renommage avec suffixe (1) (Core) et l'execution reelle (\s.py\).
5. **Ticket 5 - Logs et Resilience** : Gestion des erreurs I/O et logging.
