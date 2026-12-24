# rules

Clash（mihomo）与 Loon 共用的规则集。本仓库是公开的，不放 VPS 域名 / IP、订阅链接和令牌。

`.list` 文件两端通用，订阅链接：`https://raw.githubusercontent.com/beihaijiandui-solon/rules/main/<目录>/<文件名>`。Clash 里写 `behavior: classical, format: text`。

## `custom/`：手写规则

文件名是「类别_去向」，用途和顺序要求写在文件第一行。改规则直接改文件。

## `geosite/`、`geoip/`：第三方规则的补全版

来源是 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)（GPL-3.0），由 `build.py` 生成，不要手改。

- `geosite/`：官方规则加上官方缺少的域名
- `geosite/ads.list`：官方 `category-ads-all` 与 [Repcz/Tool](https://github.com/Repcz/Tool) 的 Reject 名单合并，去掉误伤（`extra.json` 的 `ads_exclude`）
- `geoip/`：官方规则，每条加 `no-resolve`，只匹配直接用 IP 的连接
- 补充内容写在 `extra.json`，改完运行 `python3 build.py` 后提交
- GitHub Actions（`.github/workflows/update.yml`）每天北京时间 03:23 左右运行 `build.py`，有变化就提交；也可以在 Actions 页手动运行。上游下载失败或条数骤减一半以上时任务报错，保留旧规则

## 转换的 .mrs 规则集

- `ai/Ai.mrs`：由 https://ddgksf2013.top/filter/Ai.yaml 转换（101 条 DOMAIN / DOMAIN-SUFFIX）
- `ai/Ai.domain.txt`：转换用的中间文本
- `apple/AppleIntelligence.mrs`：由 https://raw.githubusercontent.com/ddgksf2013/Filter/refs/heads/master/AppleIntelligence.list 转换（11 条 DOMAIN-SUFFIX，Apple Intelligence / Siri 相关域名）
- `apple/AppleIntelligence.domain.txt`：转换用的中间文本
- `apple/AppleIntelligence.list`：同一份规则的 Loon / Surge 文本版（`DOMAIN-SUFFIX,域名`），订阅链接：https://raw.githubusercontent.com/beihaijiandui-solon/rules/main/apple/AppleIntelligence.list

重新生成：`mihomo convert-ruleset domain text ai/Ai.domain.txt ai/Ai.mrs`

重新生成 Apple Intelligence：`mihomo convert-ruleset domain text apple/AppleIntelligence.domain.txt apple/AppleIntelligence.mrs`

订阅链接：https://raw.githubusercontent.com/beihaijiandui-solon/rules/main/apple/AppleIntelligence.mrs
