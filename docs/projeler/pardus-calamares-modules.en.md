# pardus-calamares-modules

`pardus-calamares-modules` contains custom modules for the Calamares installer. The only module in the repository is the `welcome-autoinst` view module.

- **Repository:** [pardusc/pardus-calamares-modules](https://github.com/pardusc/pardus-calamares-modules)
- **Package:** `pardus-calamares-modules`
- **Build dependencies:** `calamares`, `cmake`, `debhelper-compat (= 13)`, `libyaml-cpp-dev`, `libkf6coreaddons-dev`, `qt6-base-dev`, `qt6-tools-dev`, `qt6-svg-dev`, `qt6-declarative-dev`

## The welcome-autoinst module

`welcome-autoinst` is a view module (`TYPE viewmodule`) for the Calamares welcome page. It is built with CMake and uses Qt6, KF6 CoreAddons, DBus, and Network.

- It adds an automatic installation button to the welcome page (`autoInstall.enabled`). The button uses the username, password, hostname, and full name values from the configuration.
- It runs requirement checks: storage, RAM, power source, internet, administrator (root) privileges, and screen size. The `check` and `required` lists in the module configuration select which checks run and which are mandatory.
- Support, known issues, release notes, and donate links can be shown or hidden with the `show*` settings. If a setting is a boolean, the URL is taken from `branding.desc`; a setting can also be given a direct URL.
- Turkish and English translations are in `lang/welcome-automated_tr.ts` and `lang/welcome-automated_en.ts`.

The sample configuration for the module is `welcome-autoinst/welcome-autoinst.conf`. The configuration used by the installer is kept in `etc/calamares/modules/welcome-autoinst.conf` in the `pardus-calamares-settings` repository.

## Repository layout

- `welcome-autoinst/`: module sources (`WelcomeViewStep`, `WelcomePage`, `Config`), the `checker/` requirement classes, `WelcomePage.ui`, translations, and the sample configuration.
- `CMakeLists.txt`: top-level CMake file; adds the `welcome-autoinst` subdirectory.
- `debian/`: Debian packaging files.

## Building

Steps from the GitHub Actions workflow (Debian trixie container):

```sh
apt update
apt install devscripts equivs -y
mk-build-deps --install --tool="apt-get -o Debug::pkgProblemResolver=yes -y"
debuild -us -uc -b
```
