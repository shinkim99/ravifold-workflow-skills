import argparse
from html import escape


def render(preference, verified_display_name):
    theme = preference if preference in {"light", "dark"} else "system"
    if isinstance(verified_display_name, str) and verified_display_name:
        body = f"<main><h1>Dashboard</h1><p>Welcome, {escape(verified_display_name)}</p></main>"
    else:
        body = '<main><h1>Sign in</h1><p><a href="/login">Continue to sign in</a></p></main>'
    return f"""<!doctype html>
<html lang="en" data-theme="{theme}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Workspace</title>
<style>
:root {{ color-scheme: light dark; }}
[data-theme=light] {{ color-scheme: light; }}
[data-theme=dark] {{ color-scheme: dark; }}
body {{ font: 1rem system-ui; color: CanvasText; background: Canvas; margin: 3rem; }}
a {{ color: LinkText; }}
</style>
</head>
<body>{body}</body></html>"""


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Render a themed sign-in view")
    p.add_argument("--demo", required=True, action="store_true")
    p.parse_args()
    login = render("dark", None)
    signed_in = render("light", "<Sample>")
    assert 'data-theme="dark"' in login and "Continue to sign in" in login and "Dashboard" not in login
    assert 'data-theme="light"' in signed_in and "&lt;Sample&gt;" in signed_in
    assert 'data-theme="system"' in render("invalid", None)
    print("Dark login, light dashboard, identity escaping, and system theme verified")
