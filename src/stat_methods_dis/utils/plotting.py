from pathlib import Path
import matplotlib.pyplot as plt

FIG_DIR = Path(__file__).resolve().parents[3] / "reports" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

def save_show(fig, name: str, tight=True, dpi=120):
    if tight:
        fig.tight_layout()
    out = FIG_DIR / f"{name}.png"
    fig.savefig(out, dpi=dpi)
    print(f"Saved figure to {out}")
    plt.show()
