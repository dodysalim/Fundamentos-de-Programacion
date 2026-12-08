"""Fundamentos: funciones, validación, listas y estadísticas básicas."""
from statistics import mean


def summarize(values: list[float]) -> dict[str, float]:
    """Return count, minimum, maximum, and arithmetic mean."""
    if not values:
        raise ValueError("At least one number is required / Ingrese al menos un número")
    return {"count": len(values), "min": min(values), "max": max(values), "mean": mean(values)}


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Basic statistics / Estadística básica")
    parser.add_argument("numbers", nargs="+", type=float, help="Numbers / Números")
    args = parser.parse_args()
    for label, value in summarize(args.numbers).items():
        print(f"{label}: {value:g}")


if __name__ == "__main__":
    main()
