
from httptools import report, PATHS


def main():
    rezultate = []

    for path in PATHS:
        rezultat = report(path)
        rezultat["path"] = path
        rezultate.append(rezultat)

    reusite = [r for r in rezultate if r["status"] == 200]
    reusite.sort(key=lambda r: r["seconds"], reverse=True)

    for r in reusite:
        print(f"{r['path']} -> {r['status']}, {r['seconds']} secunde")

    print(f"Reusite: {len(reusite)} | Esuate: {len(rezultate) - len(reusite)}")


if __name__ == "__main__":
    main()

