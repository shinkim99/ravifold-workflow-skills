---
name: desktop-app-packaging
description: Build a local Windows executable with PyInstaller and verify the packaged application's normal input and self-check before release.
---

Build into an isolated target on the operating system you intend to support. Start with a console build so startup errors are visible. Test the packaged binary in a clean working directory, inspect its files and hash, and validate code signing or your installer separately if the distribution requires them.

Install PyInstaller in your project environment. Run `python scripts/build.py --output ./demo-package` into a new directory. The packaged synthetic utility imports a small temperature list and is opened by the build helper under its normal command line.
