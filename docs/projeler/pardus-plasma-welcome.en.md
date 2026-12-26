# pardus-plasma-welcome

`pardus-plasma-welcome` provides Pardus community customizations for the KDE Plasma Welcome Center. It does not modify the upstream `plasma-welcome` application; it uses the upstream extension points.

- **Repository:** [pardusc/pardus-plasma-welcome](https://github.com/pardusc/pardus-plasma-welcome)
- **Packages:** `pardus-plasma-welcome`, `pardus-plasma-welcome-live`

## Packages

| Package | What it does |
| --- | --- |
| `pardus-plasma-welcome` | Installs the community page (`extra-pages/01-PardusCommunity.qml`) and the welcome customization (`intro-customization.desktop`). It can be used on both the live image and the installed system. |
| `pardus-plasma-welcome-live` | Provides live-session integration. The `/usr/lib/live/config/0045-pardus-plasma-welcome` hook writes the live user's `~/.config/plasma-welcomerc` file. It is intended only for the live image and is removed from the installed system by Calamares. |

## How it works

- The community page is defined in `usr/share/plasma/plasma-welcome/extra-pages/01-PardusCommunity.qml`; it includes project links, issue reporting, and the contributing guide.
- `usr/share/plasma/plasma-welcome/intro-customization.desktop` adds the Pardus KDE link to the standard welcome page.
- The live-session hook finds the `LIVE_USERNAME` user or the UID 1000 user and, without overwriting an existing `plasma-welcomerc` file, writes `LiveEnvironment=true` and `LiveInstaller=install-pardus` when `install-pardus.desktop` is present.

## Integration

- The live image must include both `pardus-plasma-welcome` and `pardus-plasma-welcome-live`. It also needs `plasma-welcome`, `live-config`, `pardus-calamares-settings` (`install-pardus.desktop`), `pkexec`, and a working PolicyKit agent.
- Only `pardus-plasma-welcome` should remain on the installed system. `pardus-plasma-welcome-live` is in Calamares' `packages.conf` removal list.
- See [`docs/INTEGRATION.md`](https://github.com/pardusc/pardus-plasma-welcome/blob/master/docs/INTEGRATION.md) in the repository for details.

## Building

Steps from the README:

```sh
sudo apt install devscripts equivs
sudo mk-build-deps --install
dpkg-buildpackage -us -uc -b
```

The GitHub Actions workflow builds the packages in a Debian trixie container, checks them with `lintian`, and uploads the `.deb` files as artifacts.

## Contributing

See [`CONTRIBUTING.md`](https://github.com/pardusc/pardus-plasma-welcome/blob/master/CONTRIBUTING.md) in the repository for the rules and check commands.
