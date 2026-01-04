# --- Les Fonctions ---

def enregistrer_source(url):
    try:
        with console.status("[bold green]Récupération du code..."):
            r = requests.get(url, timeout=10)
        nom = "source_" + url.split("//")[-1].replace("/", "_") + ".html"
        with open(nom, "w", encoding="utf-8") as f:
            f.write(r.text)
        console.print(f"\n[bold green]✔[/bold bold green] Code source enregistré dans :>
    except Exception as e:
        console.print(f"[bold red]Erreur : {e}[/bold red]")

def info_site(url):
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, 'html.parser')

        info_table = Table(title=f"Rapport pour {url}", border_style="green")
        info_table.add_column("Analyse", style="cyan")
        info_table.add_column("Résultat", style="white")

        info_table.add_row("Titre de la page", soup.title.string if soup.title else "N/>
        info_table.add_row("Serveur Web", r.headers.get('Server', 'Inconnu'))
        info_table.add_row("Liens trouvés", str(len(soup.find_all('a'))))
        info_table.add_row("Images trouvées", str(len(soup.find_all('img'))))

        console.print(info_table)
    except Exception as e:
        console.print(f"[bold red]Erreur : {e}[/bold red]")

def scanner_secu(url):
    console.print("\n[bold orange3]🔍 Analyse des en-têtes de sécurité...[/bold orange3>
    try:
        r = requests.get(url, timeout=10)
        h = r.headers
        vulnerabilites = []     if 'X-Frame-Options' not in h:
            vulnerabilites.append("⚠️  Absence de X-Frame-Options (Risque de Clickjackin>
        if 'Content-Security-Policy' not in h:
            vulnerabilites.append("⚠️  Pas de CSP (Vulnérable aux injections XSS)")
        if 'X-Content-Type-Options' not in h:
            vulnerabilites.append("⚠️  MIME Sniffing possible")

        if not vulnerabilites:
            console.print("[bold green]✅ Sécurité basique détectée.[/bold green]")
        else:
            for v in vulnerabilites:
                console.print(v)
    except Exception as e:
        console.print(f"[bold red]Erreur scan : {e}[/bold red]")

# --- Boucle ---

while True:
    os.system('clear')
    menu_principal()
    choix = Prompt.ask("\n[bold]Votre choix[/bold]", choices=["1", "2", "3", "4", "5"])

    if choix == "5":
        console.print("[bold yellow]Fermeture de l'application...[/bold yellow]")
        break

    cible = get_url()

    if choix == "1":
        enregistrer_source(cible)
    elif choix == "2":
        # Pour une vraie copie exacte, on fait au moins le HTML pour l'instant
        enregistrer_source(cible)
        console.print("[italic]Note : Pour copier les images et CSS, un script plus com>
    elif choix == "3":
        info_site(cible)
    elif choix == "4":scanner_secu(cible)

    input("\nAppuyez sur Entrée pour revenir au menu...")
