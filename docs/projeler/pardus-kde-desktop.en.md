# pardus-kde-desktop

`pardus-kde-desktop` is the metapackage for the KDE Plasma-based Pardus desktop. The repository contains packaging files rather than application files; the package installs the desktop through the dependencies defined in `debian/control`.

- **Repository:** [pardusc/pardus-kde-desktop](https://github.com/pardusc/pardus-kde-desktop)
- **Package:** `pardus-kde-desktop`

## Package dependencies

Direct dependencies:

- `kde-plasma-desktop`
- `sddm`
- `pardus-common-desktop`
- `pardus-kde-settings`
- `pardus-plasma-welcome`
- `plasma-nm`
- `konsole`
- `dolphin`

Recommended packages:

- `ark`
- `calamares`
- `cups`
- `kate`
- `mpv`
- `okular`
- `pardus-about`
- `pardus-image-writer`
- `pardus-package-installer`
- `pardus-update`
- `pardus-usb-formatter`
- `pardus-software`
- `power-profiles-daemon`
- `unrar-free`

## Building

The repository contains the Debian packaging files under `debian/` and the `.github/workflows/build.yml` workflow. The build steps from the workflow are:

```sh
sudo apt update
sudo apt install devscripts equivs -y
sudo mk-build-deps --install
debuild -us -uc -b
```
