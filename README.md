# rules

Clash/mihomo 规则集（.mrs，behavior: domain）。

- `ai/Ai.mrs`：由 https://ddgksf2013.top/filter/Ai.yaml 转换（101 条 DOMAIN / DOMAIN-SUFFIX）
- `ai/Ai.domain.txt`：转换用的中间文本
- `apple/AppleIntelligence.mrs`：由 https://raw.githubusercontent.com/ddgksf2013/Filter/refs/heads/master/AppleIntelligence.list 转换（11 条 DOMAIN-SUFFIX，Apple Intelligence / Siri 相关域名）
- `apple/AppleIntelligence.domain.txt`：转换用的中间文本
- `apple/AppleIntelligence.list`：同一份规则的 Loon / Surge 文本版（`DOMAIN-SUFFIX,域名`），订阅链接：https://raw.githubusercontent.com/beihaijiandui-solon/rules/main/apple/AppleIntelligence.list

重新生成：`mihomo convert-ruleset domain text ai/Ai.domain.txt ai/Ai.mrs`

重新生成 Apple Intelligence：`mihomo convert-ruleset domain text apple/AppleIntelligence.domain.txt apple/AppleIntelligence.mrs`

订阅链接：https://raw.githubusercontent.com/beihaijiandui-solon/rules/main/apple/AppleIntelligence.mrs

## Loon IP 规则（`loon/geoip/`）

由 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)（GPL-3.0）的 geoip 文本规则转换，与 Clash 使用的 `geoip/*.mrs` 同源，每条都带 `no-resolve`。

- 文件：`ad`、`ai`、`apple`、`cn`、`facebook`、`google`、`netflix`、`private`、`telegram`、`twitter`
- 订阅链接：`https://raw.githubusercontent.com/beihaijiandui-solon/rules/main/loon/geoip/<名称>.list`
- 更新内容：运行 `python3 loon/build_geoip.py` 后提交
