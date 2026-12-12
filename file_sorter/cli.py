"""Point d'entrée CLI du file-sorter (Ticket 1).

Accepte deux arguments obligatoires :
- folder   : dossier à trier (doit exister)
- config   : chemin du fichier de configuration (doit exister)
"""

from pathlib import Path

import typer

app = typer.Typer(help="Trie automatiquement les fichiers d'un dossier cible.")


@app.command()
def sort(
    folder: Path = typer.Argument(
        ...,
        help="Dossier à trier.",
        exists=True,
        file_okay=False,
        dir_okay=True,
        readable=True,
        resolve_path=True,
    ),
    config: Path = typer.Argument(
        ...,
        help="Chemin du fichier de configuration (JSON).",
        exists=True,
        file_okay=True,
        dir_okay=False,
        readable=True,
        resolve_path=True,
    ),
) -> None:
    """Lance le tri des fichiers de FOLDER selon la configuration CONFIG."""
    typer.echo(f"Dossier cible  : {folder}")
    typer.echo(f"Configuration  : {config}")
