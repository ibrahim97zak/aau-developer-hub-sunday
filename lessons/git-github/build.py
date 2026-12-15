
"""Build the Git & GitHub lesson from its HTML components."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LESSON = Path(__file__).resolve().parent
COMPONENTS = LESSON / "components"


def read_component(name):
    return (COMPONENTS / f"{name}.html").read_text(encoding="utf-8").strip()


def build():
    header_path = ROOT / "homepage" / "components" / "header.html"
    header = header_path.read_text(encoding="utf-8").strip()

    # Keep the shared header, but point its links to the homepage.
    header = header.replace('href="index.html"', 'href="../../index.html"')
    header = header.replace('href="#lessons"', 'href="../../index.html#lessons"')
    header = header.replace('href="#contribute"', 'href="../../index.html#contribute"')

    names = [
        "introduction",
        "git-vs-github",
        "key-concepts",
        "workflow",
        "knowledge-check",
        "resources",
    ]

    sections = "\n\n".join(read_component(name) for name in names)

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Git &amp; GitHub for Beginners</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
{header}
{read_component("lesson-nav")}

<main id="main" tabindex="-1">
{sections}
</main>

<footer class="site-footer">
  <p>Git &amp; GitHub for Beginners | AAU Developer Hub</p>
</footer>
</body>
</html>
"""


if __name__ == "__main__":
    output = LESSON / "index.html"
    output.write_text(build(), encoding="utf-8")
    print("Git & GitHub lesson built successfully.")
