import importlib
import sys


REQUIRED_MODULES = {
    "langchain": "langchain",
    "langchain-openai": "langchain_openai",
    "langchain-community": "langchain_community",
    "langchain-postgres": "langchain_postgres",
    "python-dotenv": "dotenv",
    "psycopg[binary]": "psycopg",
    "pypdf": "pypdf",
}


def main() -> int:
    missing: list[str] = []

    print("Verificando dependencias do projeto...\n")

    for package_name, module_name in REQUIRED_MODULES.items():
        try:
            importlib.import_module(module_name)
            print(f"[OK] {package_name}")
        except Exception:
            print(f"[FALTA] {package_name}")
            missing.append(package_name)

    if missing:
        print("\nDependencias ausentes:")
        for package_name in missing:
            print(f"- {package_name}")
        print("\nInstale com: pip install -r requirements.txt")
        return 1

    print("\nTudo certo: todas as bibliotecas estao instaladas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
