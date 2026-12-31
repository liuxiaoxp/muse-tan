# muse-tan — 让 Muse 免登录读 X 帖子

Muse 能读很多平台，唯独 X 帖子常常读不到全文。这个技能包给 Muse 装上读帖能力：不用 X 账号、不用 Premium、不用 API key、不用浏览器。

三层只读兜底，依次尝试：

1. **FxTwitter**（主力）：全文、作者、点赞/转发/回复数、媒体直链，数字最全
2. **vxTwitter**（备用）：同形数据，数字可能略滞后
3. **官方 oEmbed**（保底）：只有正文和作者

## 用法

```bash
python3 scripts/muse_tan.py "https://x.com/<user>/status/<id>"
python3 scripts/muse_tan.py <post-id> --json
```

退出码：0 成功，2 目标格式不对，3 三层都读不到。

## 边界

- 只读公开帖：不发帖、不点赞、不回复、不关注、不私信
- 搜索、书签、时间线不在范围内
- 单帖加引用帖；作者长串和回复串需要更重的工具
- 不要拿它批量采集，一条链接一次读取

## English

muse-tan lets Muse read a public X post with no account, no Premium, no API key and no browser. Three read-only layers: FxTwitter first (full text, author, counts, media links), vxTwitter as backup, official oEmbed as last resort. Public posts only; no posting, liking, replying or following. Search and timelines are out of scope.

```bash
python3 scripts/muse_tan.py "https://x.com/<user>/status/<id>" [--json]
```

MIT License.
