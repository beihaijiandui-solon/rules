#!/usr/bin/env python3
"""把 MetaCubeX 官方 geoip 文本规则转换成带 no-resolve 的 Loon 规则，写入 loon/geoip/。"""

import ipaddress
import pathlib
import urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta"
SOURCES = {
    "ad": "geo/geoip",
    "ai": "geo/geoip",
    "apple": "geo-lite/geoip",
    "cn": "geo/geoip",
    "facebook": "geo/geoip",
    "google": "geo/geoip",
    "netflix": "geo/geoip",
    "private": "geo/geoip",
    "telegram": "geo/geoip",
    "twitter": "geo/geoip",
}
OUT_DIR = pathlib.Path(__file__).resolve().parent / "geoip"


def convert(name: str) -> tuple[str, str, int]:
    url = f"{BASE}/{SOURCES[name]}/classical/{name}.list"
    with urllib.request.urlopen(url, timeout=60) as resp:
        text = resp.read().decode("utf-8")
    rules = []
    for line in text.splitlines():
        if not line.strip():
            continue
        kind, cidr = line.strip().split(",")[:2]
        if kind not in ("IP-CIDR", "IP-CIDR6"):
            raise ValueError(f"{name}: 不支持的规则 {line}")
        net = ipaddress.ip_network(cidr)
        rules.append(f"{'IP-CIDR' if net.version == 4 else 'IP-CIDR6'},{net},no-resolve")
    if not rules:
        raise ValueError(f"{name}: 来源为空 {url}")
    return name, "\n".join([f"# 来源：{url}", *rules]) + "\n", len(rules)


def main() -> None:
    with ThreadPoolExecutor() as pool:
        results = list(pool.map(convert, SOURCES))
    OUT_DIR.mkdir(exist_ok=True)
    for name, text, count in results:
        (OUT_DIR / f"{name}.list").write_text(text, encoding="utf-8", newline="\n")
        print(f"{name}.list {count} 条")


if __name__ == "__main__":
    main()
