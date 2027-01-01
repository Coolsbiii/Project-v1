import sys


def main() -> int:
    if len(sys.argv) > 1:
        from gallery_unlocker.cli import main as run_cli

        return run_cli()
    from gallery_unlocker.app import main as run_window

    return run_window()


if __name__ == "__main__":
    sys.exit(main())
