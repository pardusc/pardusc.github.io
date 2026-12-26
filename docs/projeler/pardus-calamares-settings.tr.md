# pardus-calamares-settings

`pardus-calamares-settings`, Pardus GNU/Linux için Calamares kurulum ekranının markalamasını ve yapılandırmasını sağlar. README'ye göre Debian Calamares ayarlarının Pardus uyarlamasıdır.

- **Depo:** [pardusc/pardus-calamares-settings](https://github.com/pardusc/pardus-calamares-settings)
- **Paket:** `pardus-calamares-settings`
- **Bağımlılıklar:** `calamares`, `pardus-calamares-modules`, `pkexec`

## İçerik

- `etc/calamares/branding/pardus/`: Pardus marka bileşeni (`branding.desc`), logo ve karşılama görselleri, `show.qml` slayt gösterisi.
- `etc/calamares/settings.conf`: kurulum adımlarının sırası. İlk sayfa `welcome-autoinst`, son sayfa `finished` modülüdür.
- `etc/calamares/modules/`: `welcome-autoinst`, `bootloader`, `displaymanager`, `finished`, `fstab`, `locale` (varsayılan bölge `Europe/Istanbul`), `luksopenswaphookcfg`, `machineid`, `mount`, `packages`, `unpackfs`, `users` modül ayarları.
- `usr/lib/calamares/modules/` ve `usr/share/calamares/helpers/`: `bootloader-config`, `dpkg-unsafe-io`, `dpkg-unsafe-io-undo`, `sources-media`, `sources-media-unmount` ve `sources-final` iş modülleri ile yardımcı betikleri.
- `usr/share/applications/install-pardus.desktop`: `pkexec /usr/bin/calamares` komutunu çalıştıran "Pardus Yükle" kısayolu.

`packages.conf`, kurulum sonunda canlı ortama özgü paketleri kaldırır: `live-boot`, `live-config`, `live-tools` ve ilgili live paketlerinin yanı sıra `pardus-calamares-settings`, `pardus-plasma-welcome-live` ve `pardus-installer`.

## Derleme

README'deki adımlar:

```sh
apt update
apt install git devscripts equivs -y
git clone https://github.com/pardusc/pardus-calamares-settings && cd pardus-calamares-settings
mk-build-deps --install
debuild -us -uc -b
```
