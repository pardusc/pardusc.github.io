"""Generate per-language search indexes after the i18n builds finish.

mkdocs-static-i18n merges every language's search entries into a single
``search/search_index.json``. This hook splits that index into one file per
built language so the client can load only the current language's content.
"""

import json
from pathlib import Path

from mkdocs.plugins import event_priority


@event_priority(-200)
def on_post_build(config, **kwargs):
    i18n = config.plugins.get("i18n")
    if i18n is None:
        return

    build_languages = i18n.build_languages
    default_language = i18n.default_language

    search_dir = Path(config["site_dir"]) / "search"
    index_file = search_dir / "search_index.json"
    if not index_file.exists():
        return

    index = json.loads(index_file.read_text(encoding="utf-8"))
    docs = index.get("docs", [])

    other_prefixes = tuple(
        f"{language}/"
        for language in build_languages
        if language != default_language
    )

    for language in build_languages:
        if language == default_language:
            filtered = [
                doc
                for doc in docs
                if not doc.get("location", "").startswith(other_prefixes)
            ]
        else:
            prefix = f"{language}/"
            filtered = [
                doc
                for doc in docs
                if doc.get("location", "").startswith(prefix)
            ]

        data = dict(index)
        data["docs"] = filtered
        data_config = dict(data.get("config") or {})
        data_config["lang"] = [language]
        data["config"] = data_config

        output = search_dir / f"search_index.{language}.json"
        output.write_text(
            json.dumps(data, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )
