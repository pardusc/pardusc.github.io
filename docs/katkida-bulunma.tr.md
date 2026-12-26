# Katkı

Pardus KDE bileşenleri GitHub'daki [pardusc](https://github.com/pardusc) organizasyonunda geliştirilir. Katkılar issue ve pull request ile yapılır.

## Depolar

| Depo | Issue |
| --- | --- |
| [`pardus-kde-desktop`](https://github.com/pardusc/pardus-kde-desktop) | [issue](https://github.com/pardusc/pardus-kde-desktop/issues) |
| [`pardus-kde-settings`](https://github.com/pardusc/pardus-kde-settings) | [issue](https://github.com/pardusc/pardus-kde-settings/issues) |
| [`pardus-plasma-welcome`](https://github.com/pardusc/pardus-plasma-welcome) | [issue](https://github.com/pardusc/pardus-plasma-welcome/issues) |
| [`pardus-calamares-settings`](https://github.com/pardusc/pardus-calamares-settings) | [issue](https://github.com/pardusc/pardus-calamares-settings/issues) |
| [`pardus-calamares-modules`](https://github.com/pardusc/pardus-calamares-modules) | [issue](https://github.com/pardusc/pardus-calamares-modules/issues) |

## Katkı kuralları

İlgili depoda varsa README ve `CONTRIBUTING.md` dosyasındaki kurallar geçerlidir. Örneğin `pardus-plasma-welcome` deposundaki [CONTRIBUTING.md](https://github.com/pardusc/pardus-plasma-welcome/blob/master/CONTRIBUTING.md) şu kuralları belirtir:

- Değişiklikleri `master` dalına gönderin.
- Upstream `plasma-welcome` kaynağını değiştirmeyin; genişletme noktalarını kullanın ve özel sayfaları `usr/share/plasma/plasma-welcome/extra-pages/` altında tutun.
- `/home` altına dosya eklemeyin ve kullanıcı yapılandırmasını paket bakım betikleriyle yazmayın.
- Kullanıcıya görünen metinleri değiştirdiğinizde `po/tr.po` dosyasını güncelleyin.
- Pull request açmadan önce `msgfmt --check po/tr.po`, `dpkg-buildpackage -us -uc -b` ve `lintian ../*.deb` komutlarını çalıştırın.
- Paket sürümünü ve `debian/changelog` dosyasını sürüm hazırlığı olmadıkça değiştirmeyin.

Projelerin lisansları ilgili depolardaki `LICENSE` ve varsa `debian/copyright` dosyalarında belirtilir. Değişiklik gönderirken bu lisanslara uygun hareket edin.

## Bu site

Bu sitenin kaynak dosyaları `pardusc/pardusc.github.io` deposunda tutulur ve MkDocs ile derlenir. İçerik düzeltmeleri için bu depoda issue açabilir veya pull request gönderebilirsiniz.
