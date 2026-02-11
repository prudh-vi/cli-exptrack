from sqlalchemy import text
from rich.console import Console
from rich.table import Table

console = Console()

def search_by_date(session, date):
    sql = "SELECT title, amount FROM expenses WHERE date = :d"
    rows = session.execute(text(sql), {"d": date}).fetchall()

    if not rows:
        console.print(f"[italic]No expenses found on {date}.[/]")
        return

    table = Table(title=f"Expenses on {date}")
    table.add_column("Title", style="cyan")
    table.add_column("Amount", justify="right", style="magenta")

    for r in rows:
        table.add_row(r[0], f"{r[1]:.2f}")

    console.print(table)

