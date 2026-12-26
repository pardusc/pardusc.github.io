# pardus-kde-settings

`pardus-kde-settings`, Pardus için varsayılan KDE Plasma ayarlarını içerir. Depodaki README'ye göre `debian/` ve `Makefile` yapısı, `pardus-xfce-settings` ve `pardus-gnome-settings` depolarıyla benzer şekilde yazılmıştır.

- **Depo:** [pardusc/pardus-kde-settings](https://github.com/pardusc/pardus-kde-settings)
- **Paket:** `pardus-kde-settings`

## İçerik

- `etc/xdg/kdeglobals`: varsayılan look-and-feel `org.pardus.light.desktop`, koyu tema `org.pardus.dark.desktop`.
- `usr/share/plasma/look-and-feel/org.pardus.light.desktop` ve `org.pardus.dark.desktop`: Pardus açık ve koyu Plasma görünümleri. Açık tema `BreezeLight` renk şemasını ve `breeze` simgelerini, koyu tema `BreezeDark` renk şemasını ve `breeze-dark` simgelerini kullanır; splash, oturum kapatma ekranı, OSD ve düzen dosyalarını içerir.
- `usr/share/wallpapers/Pardus`: Pardus duvar kağıdı paketinin metadata dosyası.
- `Makefile`: kurulumda `/usr/share/wallpapers/Pardus/contents/images` dizinini `/usr/share/backgrounds` dizinine, splash logosunu `/usr/share/desktop-base/pardus-logos/logo-text-version.svg` dosyasına sembolik bağlantıyla bağlar.

## Paket bağımlılıkları

Bağımlılıklar: `dbus-x11`, `sddm`, `plasma-desktop`, `plasma-workspace`, `breeze`, `systemsettings`, `x11-common`, `pardus-backgrounds`, `desktop-base`.

Önerilenler: `kdialog`, `numlockx`, `onboard`, `sddm-theme-breeze`, `kde-config-gtk-style`.

## Derleme

README'deki derleme komutu:

```sh
gbp buildpackage --git-ignore-new -us -uc && fakeroot debian/rules clean
```
