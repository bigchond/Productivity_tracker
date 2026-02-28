from typer.testing import CliRunner
from repoops_coach.cli import app

runner = CliRunner()

def test_ping() -> None:
    result = runner.invoke(app, ["ping"])
    assert result.exit_code == 0
    assert "pong" in result.stdout
