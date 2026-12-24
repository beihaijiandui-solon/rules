#!/usr/bin/env python3
"""从上游文本规则生成 geoip/（带 no-resolve）和 geosite/（官方规则加 extra.json 里的补充，以及合并的广告名单）。"""

import ipaddress
import json
import pathlib
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent
BASE = "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta"
ADS_URLS = (
    f"{BASE}/geo/geosite/classical/category-ads-all.list",
    "https://raw.githubusercontent.com/Repcz/Tool/X/mihomo/Rules/Reject.list",
)
ADS_TYPES = ("DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "IP-CIDR", "IP-CIDR6")  # Clash 与 Loon 都支持的类型
GEOIP = ("ad", "ai", "apple", "cn", "facebook", "google", "netflix", "private", "telegram", "twitter")


def fetch(url: str) -> list[str]:
    with urllib.request.urlopen(url, timeout=60) as resp:
        lines = [line.strip() for line in resp.read().decode("utf-8").splitlines()]
    rules = [line for line in lines if line and not line.startswith("#")]
    if not rules:
        raise ValueError(f"来源为空 {url}")
    return rules


def ip_rule(cidr: str) -> str:
    net = ipaddress.ip_network(cidr)
    return f"{'IP-CIDR' if net.version == 4 else 'IP-CIDR6'},{net},no-resolve"


def build(kind: str, name: str, extra: list[str]) -> tuple[pathlib.Path, str, str]:
    folder = "geo-lite/geoip" if (kind, name) == ("geoip", "apple") else f"geo/{kind}"
    url = f"{BASE}/{folder}/classical/{name}.list"
    rules = fetch(url)
    if kind == "geoip":
        rules = [ip_rule(rule.split(",")[1]) for rule in rules]
    added = [rule for rule in extra if rule not in rules]
    parts = [f"# 来源：{url}", *rules]
    if added:
        parts += ["# 补充", *added]
    note = f"{kind}/{name}.list 官方 {len(rules)} 条，补充 {len(added)} 条"
    return ROOT / kind / f"{name}.list", "\n".join(parts) + "\n", note


def build_ads(exclude: list[str]) -> tuple[pathlib.Path, str, str]:
    merged = dict.fromkeys(rule for url in ADS_URLS for rule in fetch(url) if rule.split(",")[0] in ADS_TYPES)
    rules = [rule for rule in merged if rule not in exclude]
    note = f"geosite/ads.list 合并 {len(merged)} 条，排除误伤 {len(merged) - len(rules)} 条"
    return (
        ROOT / "geosite" / "ads.list",
        "\n".join([*(f"# 来源：{url}" for url in ADS_URLS), *rules]) + "\n",
        note,
    )


def write(path: pathlib.Path, text: str) -> None:
    """上游内容比现有文件少一半以上时视为异常，停止更新。"""
    if path.exists() and text.count("\n") < path.read_text(encoding="utf-8").count("\n") / 2:
        raise ValueError(f"{path.name} 条数骤减，未更新")
    path.parent.mkdir(exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def main() -> None:
    extra = json.loads((ROOT / "extra.json").read_text(encoding="utf-8"))
    jobs = [("geoip", name, extra["geoip"].get(name, [])) for name in GEOIP]
    jobs += [("geosite", name, rules) for name, rules in extra["geosite"].items()]
    with ThreadPoolExecutor() as pool:
        results = list(pool.map(lambda job: build(*job), jobs))
    results.append(build_ads(extra["ads_exclude"]))
    for path, text, note in results:
        write(path, text)
        print(note)


if __name__ == "__main__":
    main()
