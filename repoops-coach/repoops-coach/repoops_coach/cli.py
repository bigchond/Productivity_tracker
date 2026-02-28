import json
import typer
from repoops_coach.scanner import scan_directory

app = typer.Typer(no_args_is_help=True)

@app.callback()
def main() -> None:
    """RepoOps Coach CLI."""
    pass

@app.command()
def ping() -> None:
    """Sanity check command."""
    typer.echo("pong")

@app.command()
def scan(path: str) -> None:
    """Scan a directory and print file statistics."""
    result = scan_directory(path)
    typer.echo(json.dumps(result))
