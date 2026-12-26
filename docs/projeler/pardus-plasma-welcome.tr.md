# pardus-plasma-welcome

`pardus-plasma-welcome`, KDE Plasma Welcome Center için Pardus topluluk özelleştirmelerini sağlar. Upstream `plasma-welcome` uygulamasını değiştirmez; upstream'in genişletme noktalarını kullanır.

- **Depo:** [pardusc/pardus-plasma-welcome](https://github.com/pardusc/pardus-plasma-welcome)
- **Paketler:** `pardus-plasma-welcome`, `pardus-plasma-welcome-live`

## Paketler

| Paket | Ne yapar |
| --- | --- |
| `pardus-plasma-welcome` | Topluluk sayfasını (`extra-pages/01-PardusCommunity.qml`) ve karşılama özelleştirmesini (`intro-customization.desktop`) kurar. Hem canlı imajda hem kurulu sistemde kullanılabilir. |
| `pardus-plasma-welcome-live` | Canlı oturum entegrasyonunu sağlar. `/usr/lib/live/config/0045-pardus-plasma-welcome` kancası canlı kullanıcının `~/.config/plasma-welcomerc` dosyasını yazar. Yalnızca canlı imaj içindir ve Calamares tarafından kurulu sistemden kaldırılır. |

## Nasıl çalışır?

- Topluluk sayfası `usr/share/plasma/plasma-welcome/extra-pages/01-PardusCommunity.qml` dosyasında tanımlanır; proje bağlantılarını, hata bildirimini ve katkı rehberini içerir.
- `usr/share/plasma/plasma-welcome/intro-customization.desktop`, standart karşılama sayfasına Pardus KDE bağlantısını ekler.
- Canlı oturum kancası, `LIVE_USERNAME` değişkenini veya UID 1000 kullanıcısını bulur; mevcut `plasma-welcomerc` dosyasını ezmeden `LiveEnvironment=true` ve `install-pardus.desktop` mevcutsa `LiveInstaller=install-pardus` değerlerini yazar.

## Entegrasyon

- Canlı imajda `pardus-plasma-welcome` ve `pardus-plasma-welcome-live` birlikte bulunmalıdır. Ayrıca `plasma-welcome`, `live-config`, `pardus-calamares-settings` (`install-pardus.desktop`), `pkexec` ve çalışan bir PolicyKit ajanı gerekir.
- Kurulu sistemde yalnızca `pardus-plasma-welcome` kalmalıdır. `pardus-plasma-welcome-live`, Calamares'in `packages.conf` kaldırma listesinde yer alır.
- Ayrıntılar için depodaki [`docs/INTEGRATION.md`](https://github.com/pardusc/pardus-plasma-welcome/blob/master/docs/INTEGRATION.md) dosyasına bakın.

## Derleme

README'deki adımlar:

```sh
sudo apt install devscripts equivs
sudo mk-build-deps --install
dpkg-buildpackage -us -uc -b
```

GitHub Actions iş akışı paketleri Debian trixie konteynerinde derler, `lintian` ile denetler ve `.deb` dosyalarını artifact olarak yükler.

## Katkı

Kurallar ve kontrol komutları için depodaki [`CONTRIBUTING.md`](https://github.com/pardusc/pardus-plasma-welcome/blob/master/CONTRIBUTING.md) dosyasına bakın.
