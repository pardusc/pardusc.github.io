# pardus-kde-desktop

`pardus-kde-desktop`, KDE Plasma tabanlı Pardus masaüstü için metapakettir. Depoda uygulama dosyası yerine paketleme dosyaları bulunur; paket, `debian/control` içinde tanımlanan bağımlılıklarla masaüstünü kurar.

- **Depo:** [pardusc/pardus-kde-desktop](https://github.com/pardusc/pardus-kde-desktop)
- **Paket:** `pardus-kde-desktop`

## Paket bağımlılıkları

Doğrudan bağımlılıklar:

- `kde-plasma-desktop`
- `sddm`
- `pardus-common-desktop`
- `pardus-kde-settings`
- `pardus-plasma-welcome`
- `plasma-nm`
- `konsole`
- `dolphin`

Önerilen paketler:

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

## Derleme

Depoda `debian/` paketleme dosyaları ve `.github/workflows/build.yml` iş akışı bulunur. İş akışındaki derleme adımları:

```sh
sudo apt update
sudo apt install devscripts equivs -y
sudo mk-build-deps --install
debuild -us -uc -b
```
