<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/wall-dark.svg">
  <img src="assets/wall-light.svg" width="100%" alt="用砖块砌成的 NATHAN，下面写着：臭搬砖的">
</picture>

你好，我是 Nathan。遇到开源项目里的 bug，我会顺手修一修，再把补丁提回去。

Hi, I'm Nathan. I fix bugs in open source projects and send the patches upstream.

## 自己砌的 · My own

| 项目 | 做什么 |
|:--|:--|
| [**FanBar**](https://github.com/NathanTian/FanBar)<br>macOS 菜单栏工具 · Swift | 风扇控制和系统监控，可以拖动曲线调转速<br>Fan control and system monitoring in the menu bar |
| [**叶历 Dayleaf**](https://github.com/NathanTian/Dayleaf)<br>macOS 菜单栏日历 · Swift | 农历、节气、放假调休、日程和待办，带桌面小组件<br>Chinese calendar in the menu bar, with agenda and widgets |

## 搬过的砖 · Bricks laid

| 项目 | 修了什么 |
|:--|:--|
| [**litestream**](https://github.com/benbjohnson/litestream)<br>SQLite 流式备份 · Go | [日志里重复的 `level` 字段](https://github.com/benbjohnson/litestream/pull/1659) ![PR 状态](https://img.shields.io/github/pulls/detail/state/benbjohnson/litestream/1659?style=flat-square&label=)<br>Duplicate `level` keys in log output |
| [**dbx**](https://github.com/t8y2/dbx)<br>跨平台数据库客户端 · Rust | [对比 MariaDB 表结构时，`uuid()` 这类默认值被当成字符串](https://github.com/t8y2/dbx/pull/15840) ![PR 状态](https://img.shields.io/github/pulls/detail/state/t8y2/dbx/15840?style=flat-square&label=)<br>MariaDB expression defaults quoted as strings in schema diffs |
| [**ChurchCRM**](https://github.com/ChurchCRM/CRM)<br>教会管理系统 · PHP | [合并两个家庭时，与其他家庭的关联会丢失](https://github.com/ChurchCRM/CRM/pull/13624) ![PR 状态](https://img.shields.io/github/pulls/detail/state/ChurchCRM/CRM/13624?style=flat-square&label=)<br>Related-family links lost when families are merged |
| [**freefall**](https://github.com/walidboulanouar/freefall)<br>macOS 语音控制助手 · Python / Swift | [DeepSeek 输出中断后，仍会执行没写完的最后一行](https://github.com/walidboulanouar/freefall/pull/816) ![PR 状态](https://img.shields.io/github/pulls/detail/state/walidboulanouar/freefall/816?style=flat-square&label=)<br>Planner ran the unfinished last line of an interrupted stream<br><br>[后台打开 Safari 后，按键找不到目标应用](https://github.com/walidboulanouar/freefall/pull/812) ![PR 状态](https://img.shields.io/github/pulls/detail/state/walidboulanouar/freefall/812?style=flat-square&label=)<br>Keys had no target after opening Safari in the background |

[全部 PR · All pull requests →](https://github.com/search?q=author%3ANathanTian+type%3Apr&type=pullrequests)
