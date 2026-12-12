"""Tests du Ticket 1 : CLI — parsing des arguments (dossier cible + config)."""

from pathlib import Path

from typer.testing import CliRunner

from file_sorter.cli import app

runner = CliRunner()


class TestCliArguments:
    """La CLI accepte les deux arguments obligatoires et les expose correctement."""

    def test_cli_requires_folder_argument(self) -> None:
        """Sans arguments, la CLI doit afficher une erreur (code non-zéro)."""
        result = runner.invoke(app, [])
        assert result.exit_code != 0

    def test_cli_requires_config_argument(self, tmp_path: Path) -> None:
        """Avec seulement le dossier cible, la CLI doit signaler l'argument manquant."""
        result = runner.invoke(app, [str(tmp_path)])
        assert result.exit_code != 0

    def test_cli_accepts_valid_arguments(self, tmp_path: Path) -> None:
        """Avec les deux arguments valides, la CLI doit retourner le code 0."""
        config_file = tmp_path / "config.json"
        config_file.write_text("{}")

        result = runner.invoke(app, [str(tmp_path), str(config_file)])

        assert result.exit_code == 0

    def test_cli_folder_must_exist(self, tmp_path: Path) -> None:
        """Si le dossier cible n'existe pas, la CLI doit lever une erreur explicite."""
        non_existent = tmp_path / "ghost_folder"
        config_file = tmp_path / "config.json"
        config_file.write_text("{}")

        result = runner.invoke(app, [str(non_existent), str(config_file)])

        assert result.exit_code != 0
        assert "exist" in result.output.lower() or "invalid" in result.output.lower()

    def test_cli_config_must_exist(self, tmp_path: Path) -> None:
        """Si le fichier de config est absent, la CLI lève une erreur explicite."""
        non_existent_config = tmp_path / "ghost.json"

        result = runner.invoke(app, [str(tmp_path), str(non_existent_config)])

        assert result.exit_code != 0
        assert "exist" in result.output.lower() or "invalid" in result.output.lower()

    def test_cli_displays_received_paths(self, tmp_path: Path) -> None:
        """La CLI affiche les chemins reçus (feedback utilisateur minimal)."""
        config_file = tmp_path / "config.json"
        config_file.write_text("{}")

        result = runner.invoke(app, [str(tmp_path), str(config_file)])

        assert result.exit_code == 0
        # Le dossier cible et le fichier de config doivent apparaître dans la sortie
        assert str(tmp_path) in result.output
        assert str(config_file) in result.output
