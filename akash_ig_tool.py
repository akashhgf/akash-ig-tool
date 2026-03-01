import requests
import time
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from rich.panel import Panel

console = Console()

usernames = []
old_data = {}

headers = {
    "User-Agent": "Mozilla/5.0"
}


def banner():
    console.print(
        Panel.fit(
            "[bold cyan]AKASH IG LIVE MONITOR[/bold cyan]\n"
            "[green]Owner: Akash[/green]\n"
            "[yellow]Public Username Monitor Tool[/yellow]"
        )
    )


def fetch(username):
    url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}"

    try:
        r = requests.get(url, headers=headers)

        if r.status_code == 404:
            return {"status": "AVAILABLE"}

        data = r.json()["data"]["user"]

        return {
            "status": "TAKEN",
            "followers": data["edge_followed_by"]["count"],
            "posts": data["edge_owner_to_timeline_media"]["count"],
            "private": data["is_private"]
        }

    except:
        return {"status": "ERROR"}


def dashboard():
    console.clear()
    banner()

    table = Table(title="Akash IG Dashboard")

    table.add_column("Username")
    table.add_column("Status")
    table.add_column("Followers")
    table.add_column("Posts")
    table.add_column("Private")
    table.add_column("Change")

    for user in usernames:

        data = fetch(user)
        change = "-"

        if user in old_data and data["status"] == "TAKEN":

            prev = old_data[user]

            if prev.get("followers") != data.get("followers"):
                change = "Followers Changed"

            elif prev.get("posts") != data.get("posts"):
                change = "Posts Changed"

            elif prev.get("private") != data.get("private"):
                change = "Privacy Changed"

        old_data[user] = data

        if data["status"] == "AVAILABLE":
            table.add_row(user, "AVAILABLE", "-", "-", "-", "Username Free")

        elif data["status"] == "TAKEN":
            table.add_row(
                user,
                "TAKEN",
                str(data["followers"]),
                str(data["posts"]),
                str(data["private"]),
                change
            )

        else:
            table.add_row(user, "ERROR", "-", "-", "-", "Request Error")

    console.print(table)


def menu():
    banner()
    console.print("\n1 - Add Username")
    console.print("2 - Start Live Monitor")
    console.print("3 - Exit\n")


while True:

    console.clear()
    menu()

    choice = Prompt.ask("Select")

    if choice == "1":
        u = Prompt.ask("Enter username")
        usernames.append(u)

    elif choice == "2":

        if len(usernames) == 0:
            console.print("Add usernames first")
            time.sleep(2)
            continue

        while True:
            dashboard()
            console.print("\nRefreshing every 10 seconds...")
            time.sleep(10)

    elif choice == "3":
        break
