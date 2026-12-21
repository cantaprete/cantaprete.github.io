"""Confronta le pagine Hugo pubblicate e notifica IndexNow solo con --send."""
import argparse
import hashlib
from html.parser import HTMLParser
from http.client import HTTPException
import json
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.parse import unquote
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

HOST = "www.jacopodonati.it"
ROOT = f"https://{HOST}/"
KEY = "034f6afadede48620643a5944e04c00e"
ENDPOINT = "https://api.indexnow.org/indexnow"


def page_path(url):
    # Hugo genera URL di directory, senza query né frammenti.
    if not url.startswith(ROOT) or not url.endswith("/"):
        raise ValueError(f"URL non canonico: {url!r}")
    path = unquote(url[len(ROOT):], errors="strict")
    if re.search(r"[?#\\\s\x00-\x1f]|(^|/)\.{1,2}/|^/|//", path):
        raise ValueError(f"Percorso non valido: {url!r}")
    return Path(path) / "index.html"


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.excluded = False

    def handle_starttag(self, tag, attrs):
        values = {k: v or "" for k, v in attrs}
        if tag == "link" and "canonical" in values.get("rel", "").lower().split():
            self.canonicals.append(values.get("href"))
        if tag == "meta":
            if values.get("http-equiv", "").lower() == "refresh":
                self.excluded = True
            if values.get("name", "").lower() in ("robots", "bingbot", "googlebot"):
                if re.search(r"\b(noindex|none)\b", values.get("content", ""), re.I):
                    self.excluded = True


def snapshot(site):
    if (site / f"{KEY}.txt").read_bytes() != KEY.encode():
        raise ValueError("File di verifica IndexNow non valido")
    pages = {}
    sitemap = ET.parse(site / "sitemap.xml")
    for loc in sitemap.findall("{*}url/{*}loc"):
        url = loc.text.strip()
        if not url.startswith(ROOT) or not url.endswith("/"):
            continue
        if url == ROOT + "privacy/" or url.startswith(ROOT + "servicetopics/"):
            continue
        html = (site / page_path(url)).read_text(encoding="utf-8")
        meta = Metadata()
        meta.feed(html)
        if meta.excluded or meta.canonicals != [url]:
            continue
        html = re.sub(r"© [0-9]{4} Jacopo Donati</p></div></div></footer>",
                      "© Jacopo Donati</p></div></div></footer>", html)
        pages[url] = hashlib.sha256(html.encode()).hexdigest()
    if ROOT not in pages:
        raise ValueError("Homepage canonica assente, confronto interrotto")
    return pages


def notify(urls):
    payload = {"host": HOST, "key": KEY, "keyLocation": ROOT + KEY + ".txt", "urlList": urls}
    request = Request(ENDPOINT, json.dumps(payload).encode(),
                      {"Content-Type": "application/json; charset=utf-8"})
    for url in urls:
        print("IndexNow POST", url)
    try:
        with urlopen(request, timeout=20) as response:
            status = response.status
    except HTTPError as error:
        status = error.code
        error.close()
    except (OSError, HTTPException) as error:
        print(f"::warning::IndexNow senza risposta HTTP ({error}), invio rinviato")
        return False
    if status in (200, 202):
        print(f"IndexNow HTTP {status}: ricevuto" + (" (verifica in corso)" if status == 202 else ""))
        return True
    print(f"::warning::IndexNow HTTP {status}, invio rinviato")
    return False


def publish(site, previous, send=False):
    pages = snapshot(site)
    pending = []
    if previous is None:
        print(f"Prima esecuzione, registro {len(pages)} pagine senza invio")
    else:
        old = previous["pages"]
        changed = {url for url, digest in pages.items() if old.get(url) != digest}
        # Un URL ancora servito come alias o pagina esclusa non è una rimozione.
        candidates = changed | (old.keys() - pages.keys()) | set(previous["pending"])
        urls = sorted(url for url in candidates if url in pages or not (site / page_path(url)).exists())
        print(f"IndexNow: {len(urls)} URL da notificare")
        if not send:
            for url in urls:
                print(url)
            return {"pages": pages, "pending": urls}
        for start in range(0, len(urls), 10000):
            batch = urls[start:start + 10000]
            if not notify(batch):
                pending.extend(urls[start:])
                break
    return {"pages": pages, "pending": pending}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--send", action="store_true")
    args = parser.parse_args()
    previous = json.loads(args.previous.read_text()) if args.previous else None
    state = publish(args.site, previous, args.send)
    if args.send:
        Path("indexnow.json").write_text(json.dumps(state, sort_keys=True))
