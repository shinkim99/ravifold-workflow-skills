# Run a real input through a packaged Windows app

[한국어](desktop-app-packaging.ko.md) · [Collection](../collections/app-delivery.md)

Build the included Python utility with PyInstaller and exercise the resulting executable. Install PyInstaller in your project environment and supply a new output directory.

## Try it

The build helper passes temperatures 0 and 20 to the executable and checks a count of two and a mean of ten. It returns the artifact name, size and SHA-256.

Run from the extracted skill directory.

```sh
python scripts/build.py --output demo-package
```

## Install this skill

```sh
npx skills add shinkim99/ravifold-workflow-skills --skill desktop-app-packaging
```

[Download ZIP](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/desktop-app-packaging.zip) · [SHA-256](https://github.com/shinkim99/ravifold-workflow-skills/releases/download/v0.2.0/SHA256SUMS.txt) · [Skill instructions](../../skills/desktop-app-packaging/SKILL.md)
