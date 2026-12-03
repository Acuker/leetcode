# 力扣归档 · 使用说明(看这一页就够)

> README.md(仓库首页面板)是脚本自动生成的, **不要手改**; 本文件是人工维护的说明。

## 它做什么

每天自动抓取你在 leetcode.cn 上**已通过**的题目, 每题生成一个目录:

```
0001.两数之和/
  ├─ 题目.md     题面+题目标签+难度(从力扣抓取)
  ├─ code.py     你最近一次通过的代码
  └─ notes.md    你的站内笔记(没有就是空模板)
```

外加根目录 README.md 面板(按专题分组、完成统计、最近提交), 自动 commit + push 到 GitHub。

## 日常使用

**什么都不用做。** 任务计划每天 21:30 自动跑一次; 错过的会在下次开机登录后补跑。

手动触发(想立刻同步时): 右键 `sync\run_sync.ps1` → 使用 PowerShell 运行;
或任意终端执行:

```powershell
powershell -ExecutionPolicy Bypass -File "E:\UserFolders\Desktop\Agent\pppppt\leetcode\sync\run_sync.ps1"
```

## 唯一需要你操心的事: cookie 过期

登录凭证 `LEETCODE_SESSION` 一般半年到一年才过期。失效后日志里会出现
`HTTP 403` / `not signed in`, GitHub 上的更新会停。

更新方法(两分钟):

1. 浏览器打开 leetcode.cn 并登录;
2. F12(笔记本键盘 Fn+F12)→ 顶栏「应用程序/Application」→ 左侧 Cookie → https://leetcode.cn;
3. 复制 `LEETCODE_SESSION` 的值(很长一串, 全选复制)和 `csrftoken` 的值;
4. 打开 `sync\config.ini`, 把两个值替换进去, 保存。

## 文件说明

| 文件 | 说明 |
|---|---|
| `sync\config.ini` | 你的 cookie(被 .gitignore 排除, 永不上传) |
| `sync\state.json` | 已同步题目的时间戳缓存(本地状态) |
| `sync\last_run.log` | 最近一次运行日志 |
| `sync\leetcode_sync.py` | 同步脚本本体 |
| `sync\run_sync.ps1` | 任务计划调用的入口 |

## 脚本行为约定

- 幂等: 题目目录已存在且代码没变化就跳过, 不会重复生成;
- 代码为空的通过记录会被跳过, 下次自动重试;
- 一次最多抓 100 题/请求, 自动翻页;
- git 提交失败(比如没网)不影响本地生成, 有网时下次一并推上去。
