from pathlib import Path


def plan_routing(paths: list[Path], dest_root: Path) -> list[tuple[Path, Path]]:
    """Формирует план переноса файлов по расширениям без падений при отсутствии диска."""
    plans: list[tuple[Path, Path]] = []
    for src in paths:
        try:
            clean_path = Path(src)
        except TypeError:
            continue

        folder = clean_path.suffix.lower().lstrip(".") or "other"
        dst = dest_root / folder / clean_path.name
        # Реальное перемещение выполняется только после проверки src.exists()
        plans.append((src, dst))
    return plans


if __name__ == "__main__":
    sample = [Path("docs/contract.pdf"), Path("docs/invoice.xlsx")]
    for src, dst in plan_routing(sample, Path("archive")):
        if not src.exists():
            print(f"Предупреждение: файл на диске не найден (план в памяти): {src} -> {dst}")
