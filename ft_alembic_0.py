import elements


def main() -> None:
    fire = elements.create_fire()
    print("=== Alembic 0 ===")
    print("Using: 'import ...' structure to access elements.py")
    print(f"Testing create_fire: {fire}")


if __name__ == "__main__":
    main()
