# Pardus Topluluk

Pardus Gönüllü Topluluğu, Pardus GNU/Linux için topluluk projeleri geliştirir. Bu site, topluluğun Pardus KDE bileşenlerini ve bu bileşenlerin nasıl bir araya geldiğini belgeler.

## Pardus KDE

Pardus KDE, gönüllüler tarafından geliştirilen ve topluluk tarafından sürdürülen bir Pardus sürümüdür. Masaüstü ortamı olarak KDE Plasma kullanır. Ayarlar, karşılama ekranı ve kurulum bileşenleri ayrı depolarda paketlenir.

## Bileşenler

| Proje                                                              | Görevi                                                                                                   |
| ------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------- |
| [pardus-kde-desktop](projeler/pardus-kde-desktop.md)               | KDE Plasma masaüstünü ve gerekli topluluk paketlerini kuran metapaket                                    |
| [pardus-kde-settings](projeler/pardus-kde-settings.md)             | Varsayılan Plasma ayarları, Pardus açık ve koyu temaları, splash, duvar kağıdı metadata'sı ve bağlantısı |
| [pardus-plasma-welcome](projeler/pardus-plasma-welcome.md)         | Plasma Welcome Center için Pardus topluluk sayfası, karşılama bağlantısı ve canlı oturum entegrasyonu    |
| [pardus-calamares-settings](projeler/pardus-calamares-settings.md) | Calamares için Pardus markalaması, modül ayarları ve `install-pardus` kısayolu                           |
| [pardus-calamares-modules](projeler/pardus-calamares-modules.md)   | Calamares için `welcome-autoinst` modülü: otomatik kurulum düğmesi ve gereksinim denetimleri             |

Bileşenlerin paket ilişkileri ve entegrasyon notları için [Pardus KDE genel bakışına](pardus-kde/index.md) bakın.

## Depolar

Projeler GitHub'da [pardusc](https://github.com/pardusc) organizasyonunda geliştirilir. Her projenin kendi deposunda Debian paketleme dosyaları ve GitHub Actions iş akışı bulunur. Lisans bilgisi için ilgili depodaki `LICENSE` dosyasına bakın.
