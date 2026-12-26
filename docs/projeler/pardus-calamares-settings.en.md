# pardus-calamares-settings

`pardus-calamares-settings` provides branding and configuration for the Calamares installer on Pardus GNU/Linux. According to the README, it is a Pardus fork of the Debian Calamares settings.

- **Repository:** [pardusc/pardus-calamares-settings](https://github.com/pardusc/pardus-calamares-settings)
- **Package:** `pardus-calamares-settings`
- **Dependencies:** `calamares`, `pardus-calamares-modules`, `pkexec`

## Contents

- `etc/calamares/branding/pardus/`: Pardus branding component (`branding.desc`), logo and welcome images, and the `show.qml` slideshow.
- `etc/calamares/settings.conf`: installation step sequence. The first page is the `welcome-autoinst` module and the last page is `finished`.
- `etc/calamares/modules/`: module configuration for `welcome-autoinst`, `bootloader`, `displaymanager`, `finished`, `fstab`, `locale` (default region `Europe/Istanbul`), `luksopenswaphookcfg`, `machineid`, `mount`, `packages`, `unpackfs`, and `users`.
- `usr/lib/calamares/modules/` and `usr/share/calamares/helpers/`: the `bootloader-config`, `dpkg-unsafe-io`, `dpkg-unsafe-io-undo`, `sources-media`, `sources-media-unmount`, and `sources-final` job modules and their helper scripts.
- `usr/share/applications/install-pardus.desktop`: the "Install Pardus" shortcut that runs `pkexec /usr/bin/calamares`.

At the end of installation, `packages.conf` removes live-session packages: `live-boot`, `live-config`, `live-tools` and related live packages, as well as `pardus-calamares-settings`, `pardus-plasma-welcome-live`, and `pardus-installer`.

## Building

Steps from the README:

```sh
apt update
apt install git devscripts equivs -y
git clone https://github.com/pardusc/pardus-calamares-settings && cd pardus-calamares-settings
mk-build-deps --install
debuild -us -uc -b
```
