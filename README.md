# pardusc.github.io

Pardus Gönüllü Topluluğu'nun Pardus KDE bileşenleri için MkDocs sitesi: <https://pardusc.github.io/>

## İçerik

- `docs/`: Türkçe (`.tr.md`, varsayılan dil) ve İngilizce (`.en.md`) sayfalar.
- Sayfalardaki teknik bilgiler `pardusc` organizasyonundaki beş Pardus KDE deposundan derlenir:
  `pardus-kde-desktop`, `pardus-kde-settings`, `pardus-plasma-welcome`, `pardus-calamares-settings` ve
  `pardus-calamares-modules`. İlgili depoda bir değişiklik olduğunda sayfa da güncellenmelidir.
- Her sayfanın Türkçe ve İngilizce sürümü birlikte güncellenir.

## Yerel geliştirme

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Önizleme: <http://127.0.0.1:8000/>

Derleme:

```sh
mkdocs build --strict
```

Çıktı `site/` dizinine yazılır. `mkdocs-static-i18n` eklentisi Türkçe siteyi `/` altına, İngilizce siteyi `/en/` altına üretir.

## Yayın

`.github/workflows/pages.yml`, `main` dalına yapılan push'larda siteyi derler ve GitHub Pages'e yükler.

1. GitHub'da `pardusc/pardusc.github.io` adında boş bir public depo oluşturun.
2. Bu depoyu push edin.
3. Depo ayarlarında **Pages → Build and deployment → Source** olarak **GitHub Actions** seçin.

## Lisans

GPL-3.0. Ayrıntılar için [`LICENSE`](LICENSE) dosyasına bakın.
