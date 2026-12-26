# Pardus KDE

Pardus KDE is made up of community components that provide a KDE Plasma desktop for Pardus GNU/Linux. The components are developed across five repositories and connected through package dependencies and Calamares configuration.

## Components and relationships

| Component | Role | Connections |
| --- | --- | --- |
| [`pardus-kde-desktop`](../projeler/pardus-kde-desktop.md) | KDE Plasma desktop metapackage | Depends on `kde-plasma-desktop`, `sddm`, `pardus-common-desktop`, `pardus-kde-settings`, and `pardus-plasma-welcome` |
| [`pardus-kde-settings`](../projeler/pardus-kde-settings.md) | Default Plasma settings and appearance | `org.pardus.light.desktop` and `org.pardus.dark.desktop` look-and-feel components, `Pardus` wallpaper metadata |
| [`pardus-plasma-welcome`](../projeler/pardus-plasma-welcome.md) | Plasma Welcome Center community page | `pardus-plasma-welcome` and `pardus-plasma-welcome-live` for the live session |
| [`pardus-calamares-settings`](../projeler/pardus-calamares-settings.md) | Calamares branding and configuration | Depends on `pardus-calamares-modules` and `pkexec`; provides the `install-pardus.desktop` shortcut |
| [`pardus-calamares-modules`](../projeler/pardus-calamares-modules.md) | Calamares `welcome-autoinst` module | Used as the first page in `settings.conf` |

## Desktop

`pardus-kde-desktop` is a metapackage. It depends on `kde-plasma-desktop`, `sddm`, `pardus-common-desktop`, `pardus-kde-settings`, and `pardus-plasma-welcome`. `plasma-nm`, `konsole`, and `dolphin` are also direct dependencies; `ark`, `kate`, `mpv`, `okular`, `calamares`, and Pardus tools are recommended packages.

`pardus-kde-settings` defines the `org.pardus.light.desktop` look-and-feel component as the default and `org.pardus.dark.desktop` as the dark theme in `etc/xdg/kdeglobals`. The `Makefile` links `/usr/share/wallpapers/Pardus/contents/images` to `/usr/share/backgrounds` and the splash logo to the Pardus logo in `desktop-base` with symbolic links.

## Welcome screen

`pardus-plasma-welcome` uses the upstream extension points without modifying `plasma-welcome`. `extra-pages/01-PardusCommunity.qml` adds the community page, and `intro-customization.desktop` adds the Pardus KDE link to the standard welcome page. In the live session, the `pardus-plasma-welcome-live` package uses a `live-config` hook to write `LiveEnvironment=true` to the live user's `~/.config/plasma-welcomerc` file, and `LiveInstaller=install-pardus` when `install-pardus.desktop` is present. This package is intended only for the live image and is removed by Calamares at the end of installation.

## Installation

`pardus-calamares-settings` provides Calamares' `pardus` branding, module configuration, and the `install-pardus.desktop` shortcut. `etc/calamares/settings.conf` uses the `welcome-autoinst` module provided by `pardus-calamares-modules` for the first page; `packages.conf` removes live-session packages at the end of installation.

`welcome-autoinst` adds an automatic installation button to the welcome page and runs storage, RAM, power source, and administrator (root) checks. In `etc/calamares/modules/welcome-autoinst.conf`, the required checks are `storage`, `ram`, and `root`.

## Packages

| Package | Repository | Description |
| --- | --- | --- |
| `pardus-kde-desktop` | [`pardus-kde-desktop`](https://github.com/pardusc/pardus-kde-desktop) | KDE-based Pardus desktop metapackage |
| `pardus-kde-settings` | [`pardus-kde-settings`](https://github.com/pardusc/pardus-kde-settings) | Default KDE Plasma settings for Pardus |
| `pardus-plasma-welcome` | [`pardus-plasma-welcome`](https://github.com/pardusc/pardus-plasma-welcome) | Pardus community page and welcome customization for Plasma Welcome Center |
| `pardus-plasma-welcome-live` | [`pardus-plasma-welcome`](https://github.com/pardusc/pardus-plasma-welcome) | Live-session integration; used only in the live image |
| `pardus-calamares-settings` | [`pardus-calamares-settings`](https://github.com/pardusc/pardus-calamares-settings) | Pardus branding and configuration for Calamares |
| `pardus-calamares-modules` | [`pardus-calamares-modules`](https://github.com/pardusc/pardus-calamares-modules) | Custom Pardus modules for Calamares (`welcome-autoinst`) |

## Integration

!!! note "Archive and live image"

    Publishing these packages in the Pardus archive and adding them to the live image is a separate integration step. Live image and Calamares requirements are listed in [`docs/INTEGRATION.md`](https://github.com/pardusc/pardus-plasma-welcome/blob/master/docs/INTEGRATION.md).

Build instructions for each project are on its own page. Packages are built with the Debian packaging files under `debian/`.
