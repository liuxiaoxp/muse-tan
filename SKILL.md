# muse-tan：免登录读 X 帖子

## 什么时候用

- 用户发来 X/Twitter status 链接，问帖子说了什么、要全文、要核实数字时，先用本技能，不开浏览器、不向用户要账号密码 Cookie。

## 怎么跑

```text
python3 scripts/muse_tan.py "<url>"
python3 scripts/muse_tan.py "<url>" --json
```

- 输出带来源层（fxtwitter / vxtwitter / oembed），汇报时说明实际命中的是哪一层。
- FxTwitter 数字最全最准；vxTwitter 数字可能滞后；oEmbed 只有正文和作者。
- 退出码 3 表示三层都读不到，如实说读不到，不猜内容，不循环重试。

## 红线

- 只读公开帖：禁止发帖、点赞、回复、关注、私信。
- 不登录 X 读帖，不索要用户凭据。
- 不批量采集，一条链接一次读取。
- 搜索、书签、时间线不在本技能范围。
