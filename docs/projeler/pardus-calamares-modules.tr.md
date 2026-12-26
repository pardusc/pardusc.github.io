# pardus-calamares-modules

`pardus-calamares-modules`, Calamares kurulum yazılımı için Pardus'a özel modülleri içerir. Depodaki tek modül `welcome-autoinst` görünüm modülüdür.

- **Depo:** [pardusc/pardus-calamares-modules](https://github.com/pardusc/pardus-calamares-modules)
- **Paket:** `pardus-calamares-modules`
- **Derleme bağımlılıkları:** `calamares`, `cmake`, `debhelper-compat (= 13)`, `libyaml-cpp-dev`, `libkf6coreaddons-dev`, `qt6-base-dev`, `qt6-tools-dev`, `qt6-svg-dev`, `qt6-declarative-dev`

## welcome-autoinst modülü

`welcome-autoinst`, Calamares'in karşılama sayfası için bir görünüm modülüdür (`TYPE viewmodule`). CMake ile derlenir ve Qt6, KF6 CoreAddons, DBus ve Network bileşenlerini kullanır.

- Karşılama sayfasına otomatik kurulum düğmesi ekler (`autoInstall.enabled`). Düğme, yapılandırmadaki kullanıcı adı, parola, ana makine adı ve tam ad değerlerini kullanır.
- Gereksinim denetimlerini çalıştırır: depolama, RAM, güç kaynağı, internet, yönetici (root) yetkisi ve ekran boyutu. Modül yapılandırmasındaki `check` ve `required` listeleri hangi denetimlerin yapılacağını ve zorunlu olduğunu belirler.
- Destek, bilinen sorunlar, sürüm notları ve bağış bağlantıları `show*` ayarlarıyla açılıp kapatılabilir. Ayar bir boolean ise adres `branding.desc` dosyasından alınır; ayara doğrudan bir URL de yazılabilir.
- Türkçe ve İngilizce çeviriler `lang/welcome-automated_tr.ts` ve `lang/welcome-automated_en.ts` dosyalarındadır.

Modülün örnek yapılandırması `welcome-autoinst/welcome-autoinst.conf` dosyasındadır. Kurulumda kullanılan ayarlar `pardus-calamares-settings` deposundaki `etc/calamares/modules/welcome-autoinst.conf` dosyasında tutulur.

## Depo yapısı

- `welcome-autoinst/`: modül kaynakları (`WelcomeViewStep`, `WelcomePage`, `Config`), `checker/` denetim sınıfları, `WelcomePage.ui`, çeviriler ve örnek yapılandırma.
- `CMakeLists.txt`: üst düzey CMake dosyası; `welcome-autoinst` alt dizinini ekler.
- `debian/`: Debian paketleme dosyaları.

## Derleme

GitHub Actions iş akışındaki adımlar (Debian trixie konteyneri):

```sh
apt update
apt install devscripts equivs -y
mk-build-deps --install --tool="apt-get -o Debug::pkgProblemResolver=yes -y"
debuild -us -uc -b
```
