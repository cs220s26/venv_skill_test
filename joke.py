import requests
from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from rich.table import Table

response = requests.get(
    'https://icanhazdadjoke.com/search',
    params={'limit': 5},
    headers={'Accept': 'application/json'}
)
jokes = response.json()['results']

console = Console()
console.print(Rule('[bold cyan]Random Dad Jokes[/bold cyan]'))
table = Table(show_header=True, header_style='bold magenta')
table.add_column('#', style='dim')
table.add_column('Joke', style='cyan')
for i, item in enumerate(jokes, 1):
    table.add_row(str(i), item['joke'])
console.print(table)
