# Pardus KDE

Pardus KDE, Pardus GNU/Linux için KDE Plasma tabanlı masaüstünü oluşturan topluluk bileşenlerinden oluşur. Bileşenler beş depoda geliştirilir; paket bağımlılıkları ve Calamares yapılandırmasıyla birbirine bağlanır.

## Bileşenler ve ilişkileri

| Bileşen | Görevi | Bağlantıları |
| --- | --- | --- |
| [`pardus-kde-desktop`](../projeler/pardus-kde-desktop.md) | KDE Plasma masaüstü metapaketi | `kde-plasma-desktop`, `sddm`, `pardus-common-desktop`, `pardus-kde-settings` ve `pardus-plasma-welcome` paketlerine bağımlıdır |
| [`pardus-kde-settings`](../projeler/pardus-kde-settings.md) | Varsayılan Plasma ayarları ve görünüm | `org.pardus.light.desktop` ve `org.pardus.dark.desktop` look-and-feel bileşenleri, `Pardus` duvar kağıdı metadata dosyası |
| [`pardus-plasma-welcome`](../projeler/pardus-plasma-welcome.md) | Plasma Welcome Center topluluk sayfası | `pardus-plasma-welcome` ve canlı oturum için `pardus-plasma-welcome-live` |
| [`pardus-calamares-settings`](../projeler/pardus-calamares-settings.md) | Calamares markalama ve ayarları | `pardus-calamares-modules` ve `pkexec` bağımlılıkları; `install-pardus.desktop` kısayolu |
| [`pardus-calamares-modules`](../projeler/pardus-calamares-modules.md) | Calamares `welcome-autoinst` modülü | `settings.conf` içinde ilk sayfa olarak kullanılır |

## Masaüstü

`pardus-kde-desktop` bir metapakettir. `kde-plasma-desktop`, `sddm`, `pardus-common-desktop`, `pardus-kde-settings` ve `pardus-plasma-welcome` paketlerini bağımlılık olarak çeker. `plasma-nm`, `konsole` ve `dolphin` de doğrudan bağımlılıklar arasındadır; `ark`, `kate`, `mpv`, `okular`, `calamares` ve Pardus araçları önerilir.

`pardus-kde-settings`, `etc/xdg/kdeglobals` içinde varsayılan look-and-feel bileşeni olarak `org.pardus.light.desktop`, koyu tema bileşeni olarak `org.pardus.dark.desktop` tanımlar. `Makefile`, `/usr/share/wallpapers/Pardus/contents/images` dizinini `/usr/share/backgrounds` dizinine, splash logosunu da `desktop-base` paketindeki Pardus logosuna sembolik bağlantıyla bağlar.

## Karşılama ekranı

`pardus-plasma-welcome`, upstream `plasma-welcome` uygulamasını değiştirmeden genişletme noktalarını kullanır. `extra-pages/01-PardusCommunity.qml` topluluk sayfasını, `intro-customization.desktop` ise standart karşılama sayfasındaki Pardus KDE bağlantısını ekler. `pardus-plasma-welcome-live` paketi canlı oturumda `live-config` kancasıyla canlı kullanıcının `~/.config/plasma-welcomerc` dosyasına `LiveEnvironment=true` değerini, `install-pardus.desktop` mevcutsa `LiveInstaller=install-pardus` değerini de yazar. Bu paket yalnızca canlı imaj içindir; Calamares kurulum sonunda kaldırır.

## Kurulum

`pardus-calamares-settings`, Calamares'in `pardus` marka bileşenini, modül ayarlarını ve `install-pardus.desktop` kısayolunu sağlar. `etc/calamares/settings.conf` ilk sayfa olarak `pardus-calamares-modules` tarafından sağlanan `welcome-autoinst` modülünü kullanır; kurulum sonunda `packages.conf` canlı ortama özgü paketleri kaldırır.

`welcome-autoinst`, karşılama sayfasına otomatik kurulum düğmesi ekler ve depolama, RAM, güç kaynağı ve yönetici (root) yetkisi denetimlerini çalıştırır. `etc/calamares/modules/welcome-autoinst.conf` içinde zorunlu denetimler `storage`, `ram` ve `root` olarak işaretlenmiştir.

## Paketler

| Paket | Depo | Açıklama |
| --- | --- | --- |
| `pardus-kde-desktop` | [`pardus-kde-desktop`](https://github.com/pardusc/pardus-kde-desktop) | KDE tabanlı Pardus masaüstü metapaketi |
| `pardus-kde-settings` | [`pardus-kde-settings`](https://github.com/pardusc/pardus-kde-settings) | Pardus için varsayılan KDE Plasma ayarları |
| `pardus-plasma-welcome` | [`pardus-plasma-welcome`](https://github.com/pardusc/pardus-plasma-welcome) | Plasma Welcome Center için Pardus topluluk sayfası ve karşılama özelleştirmesi |
| `pardus-plasma-welcome-live` | [`pardus-plasma-welcome`](https://github.com/pardusc/pardus-plasma-welcome) | Canlı oturum entegrasyonu; yalnızca canlı imajda kullanılır |
| `pardus-calamares-settings` | [`pardus-calamares-settings`](https://github.com/pardusc/pardus-calamares-settings) | Calamares için Pardus markalaması ve yapılandırması |
| `pardus-calamares-modules` | [`pardus-calamares-modules`](https://github.com/pardusc/pardus-calamares-modules) | Calamares için Pardus'a özel modüller (`welcome-autoinst`) |

## Entegrasyon

!!! note "Arşiv ve canlı imaj"

    Bu depolardaki paketlerin Pardus arşivine girmesi ve canlı imaja eklenmesi ayrı bir entegrasyon adımıdır. Canlı imaj ve Calamares tarafındaki gereksinimler [`docs/INTEGRATION.md`](https://github.com/pardusc/pardus-plasma-welcome/blob/master/docs/INTEGRATION.md) dosyasında listelenir.

Her projenin derleme adımları kendi sayfasında yer alır. Paketler `debian/` dizinindeki Debian paketleme dosyalarıyla derlenir.
