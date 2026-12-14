"""Select the requested driver and distribution from Microsoft's installation guide."""
from os import getenv
from urllib.error import URLError
from urllib.request import urlopen

DEFAULT_DOCS = (
    "https://raw.githubusercontent.com/MicrosoftDocs/sql-docs/"
    "86e1a2947e78b11a958a1719a5ba7dae25416bcb/docs/connect/odbc/linux-mac/"
    "installing-the-microsoft-odbc-driver-for-sql-server.md"
)


def main():
    """Print one complete script or exit before Bash receives any commands."""
    distro = getenv("DISTRO", "Ubuntu")
    version = getenv("ODBC_VERSION", "18")
    try:
        with urlopen(getenv("DOCS_URL") or DEFAULT_DOCS, timeout=15) as response:
            document = response.read().decode()
    except URLError as error:
        raise SystemExit(f"Cannot download ODBC instructions: {error}") from error

    section = document.partition(f"Microsoft ODBC {version}\n")[2].partition("\n## ")[0]
    platform = section.partition(f"### [{distro}]")[2].partition("\n### ")[0]
    script, end, _ = platform.partition("```bash\n")[2].partition("```")
    if not end or not script.strip():
        raise SystemExit(f"No Bash instructions for Microsoft ODBC {version} on {distro}")
    if getenv("REMOVE_EXITS", "true").lower() == "true":
        script = "\n".join(line for line in script.splitlines() if line.strip() != "exit")
    print(script)


if __name__ == "__main__":
    main()
