# pardus-kde-settings

`pardus-kde-settings` contains the default KDE Plasma settings for Pardus. According to the repository README, its `debian/` and `Makefile` layout follows the `pardus-xfce-settings` and `pardus-gnome-settings` repositories.

- **Repository:** [pardusc/pardus-kde-settings](https://github.com/pardusc/pardus-kde-settings)
- **Package:** `pardus-kde-settings`

## Contents

- `etc/xdg/kdeglobals`: sets `org.pardus.light.desktop` as the default look-and-feel and `org.pardus.dark.desktop` as the dark theme.
- `usr/share/plasma/look-and-feel/org.pardus.light.desktop` and `org.pardus.dark.desktop`: Pardus light and dark Plasma appearances. The light theme uses the `BreezeLight` color scheme and `breeze` icons; the dark theme uses `BreezeDark` and `breeze-dark`. They include splash, logout, OSD, and layout files.
- `usr/share/wallpapers/Pardus`: metadata for the Pardus wallpaper package.
- `Makefile`: at install time, links `/usr/share/wallpapers/Pardus/contents/images` to `/usr/share/backgrounds` and the splash logo to `/usr/share/desktop-base/pardus-logos/logo-text-version.svg` with symbolic links.

## Package dependencies

Dependencies: `dbus-x11`, `sddm`, `plasma-desktop`, `plasma-workspace`, `breeze`, `systemsettings`, `x11-common`, `pardus-backgrounds`, `desktop-base`.

Recommended: `kdialog`, `numlockx`, `onboard`, `sddm-theme-breeze`, `kde-config-gtk-style`.

## Building

Build command from the README:

```sh
gbp buildpackage --git-ignore-new -us -uc && fakeroot debian/rules clean
```
