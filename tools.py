from pathlib import Path
import platform, psutil

# Outil 1 — simple : infos système
def get_system_info() -> str:
    """Retourne les infos CPU, RAM, OS."""
    ram = psutil.virtual_memory()
    return (
        f"OS: {platform.system()} {platform.release()}\n"
        f"CPU: {platform.processor()}\n"
        f"RAM totale: {ram.total / 1024**3:.1f} Go\n"
        f"RAM utilisée: {ram.percent}%"
    )

# Outil 2 — personnel : taille d'un dossier
def get_disk_usage(path: str) -> str:
    """Calcule la taille totale d'un dossier."""
    p = Path(path).expanduser()
    if not p.exists():
        return f"Erreur : le chemin {path} n'existe pas."
    total_bytes = sum(
        f.stat().st_size
        for f in p.rglob("*")
        if f.is_file()
    )
    return f"{path} → {total_bytes / 1024 / 1024:.1f} Mo"
