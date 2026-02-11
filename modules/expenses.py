from db.models import Expense, Category
from sqlalchemy import func
from rich.console import Console

console = Console()

def add_expense(session, title, amount, date, category):
    cat = session.query(Category).filter_by(name=category).first()
    if not cat:
        cat = Category(name=category)
        session.add(cat)
        session.commit()

    exp = Expense(title=title, amount=amount, date=date, category_id=cat.id)
    session.add(exp)
    session.commit()
    console.print("[bold green]✅ Expense added successfully![/]")


def update_expense(session, expense_id, title=None, amount=None):
    exp = session.get(Expense, expense_id)
    if not exp:
        console.print("[bold red]❌ Expense not found.[/]")
        return

    if title:
        exp.title = title
    if amount:
        exp.amount = amount

    session.commit()
    console.print("[bold green]✅ Expense updated.[/]")


def delete_expense(session, expense_id):
    exp = session.get(Expense, expense_id)
    if not exp:
        console.print("[bold red]❌ Expense not found.[/]")
        return

    session.delete(exp)
    session.commit()
    console.print("[bold green]✅ Expense deleted.[/]")

