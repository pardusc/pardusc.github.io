# Pardus Community

The Pardus volunteer community develops community projects for Pardus GNU/Linux. This site documents the community's Pardus KDE components and how they fit together.

## Pardus KDE

Pardus KDE is a community-maintained edition of Pardus, built by volunteers. It uses KDE Plasma as its desktop environment. Settings, the welcome screen, and installer components are packaged in separate repositories.

## Components

| Project | Role |
| --- | --- |
| [pardus-kde-desktop](projeler/pardus-kde-desktop.md) | Metapackage that installs the KDE Plasma desktop and the required community packages |
| [pardus-kde-settings](projeler/pardus-kde-settings.md) | Default Plasma settings, Pardus light and dark themes, splash, and wallpaper metadata and link |
| [pardus-plasma-welcome](projeler/pardus-plasma-welcome.md) | Pardus community page, welcome link, and live-session integration for Plasma Welcome Center |
| [pardus-calamares-settings](projeler/pardus-calamares-settings.md) | Pardus branding, module configuration, and the `install-pardus` shortcut for Calamares |
| [pardus-calamares-modules](projeler/pardus-calamares-modules.md) | The `welcome-autoinst` module for Calamares: automatic installation button and requirement checks |

See the [Pardus KDE overview](pardus-kde/index.md) for package relationships and integration notes.

## Repositories

The projects are developed in the [pardusc](https://github.com/pardusc) organization on GitHub. Each project has its own repository with Debian packaging files and a GitHub Actions workflow. See the `LICENSE` file in each repository for license information.
