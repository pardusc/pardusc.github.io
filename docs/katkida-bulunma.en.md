# Contributing

The Pardus KDE components are developed in the [pardusc](https://github.com/pardusc) organization on GitHub. Contributions are made through issues and pull requests.

## Repositories

| Repository | Issues |
| --- | --- |
| [`pardus-kde-desktop`](https://github.com/pardusc/pardus-kde-desktop) | [issues](https://github.com/pardusc/pardus-kde-desktop/issues) |
| [`pardus-kde-settings`](https://github.com/pardusc/pardus-kde-settings) | [issues](https://github.com/pardusc/pardus-kde-settings/issues) |
| [`pardus-plasma-welcome`](https://github.com/pardusc/pardus-plasma-welcome) | [issues](https://github.com/pardusc/pardus-plasma-welcome/issues) |
| [`pardus-calamares-settings`](https://github.com/pardusc/pardus-calamares-settings) | [issues](https://github.com/pardusc/pardus-calamares-settings/issues) |
| [`pardus-calamares-modules`](https://github.com/pardusc/pardus-calamares-modules) | [issues](https://github.com/pardusc/pardus-calamares-modules/issues) |

## Contribution rules

Where present, the rules in a repository's README and `CONTRIBUTING.md` apply. For example, [CONTRIBUTING.md](https://github.com/pardusc/pardus-plasma-welcome/blob/master/CONTRIBUTING.md) in `pardus-plasma-welcome` states the following rules:

- Target the `master` branch.
- Do not patch upstream `plasma-welcome`; use the extension points and keep custom pages under `usr/share/plasma/plasma-welcome/extra-pages/`.
- Do not add files to `/home`, and do not use maintainer scripts to write user configuration.
- Update `po/tr.po` when you add or change user-visible strings.
- Before opening a pull request, run `msgfmt --check po/tr.po`, `dpkg-buildpackage -us -uc -b`, and `lintian ../*.deb`.
- Do not bump the package version or edit `debian/changelog` unless the change is a release preparation.

The license for each project is stated in its `LICENSE` file and, where present, `debian/copyright`. Follow those licenses when contributing.

## This site

The source files for this site are kept in the `pardusc/pardusc.github.io` repository and built with MkDocs. To correct content, open an issue or send a pull request in that repository.
