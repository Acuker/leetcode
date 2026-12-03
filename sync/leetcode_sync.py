#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
leetcode_sync.py — 力扣中国 (leetcode.cn) 刷题自动归档到 GitHub

功能:
  1. 用 cookie 拉取你所有「已通过 (AC)」题目列表
  2. 每题一个目录: 0001.两数之和/
       README.md   — 题目信息 + 提交记录 (每次同步自动更新, 别手改)
       notes.md    — 思路笔记 (脚本只在首次创建, 之后完全归你写)
       solution.py — 最新一次 AC 的代码 (有新提交时自动更新)
  3. 顶层 README.md 总面板: AC 统计 + 全目录表 (自动生成)
  4. git 提交 + 推送

用法:
  python leetcode_sync.py [--dry-run] [--no-push] [--limit N]

凭证 (必填): sync/config.ini
  [leetcode]
  LEETCODE_SESSION=粘贴浏览器里的 LEETCODE_SESSION 值
  csrftoken=粘贴浏览器里的 csrftoken 值
  (F12 → 应用/Network → Cookie; 丢了就重新复制一次)
"""

import configparser
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from datetime import datetime

GQL = "https://leetcode.cn/graphql/"
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)          # 仓库根 = sync 的上一级
CONFIG = os.path.join(HERE, "config.ini")
STATE = os.path.join(HERE, "state.json")

LANG_EXT = {
    "python3": "py", "python": "py", "pandas": "py", "mysql": "sql",
    "cpp": "cpp", "c": "c", "java": "java", "javascript": "js",
    "typescript": "ts", "go": "go", "golang": "go", "rust": "rs",
    "csharp": "cs", "kotlin": "kt", "swift": "swift", "ruby": "rb",
    "php": "php", "scala": "scala", "bash": "sh", "elixir": "ex",
    "dart": "dart", "racket": "rkt", "erlang": "erl", "objectivec": "m",
}
DIFF_CN = {"EASY": "简单", "MEDIUM": "中等", "HARD": "困难"}

SOLVED_QUERY = """
query($limit:Int!,$skip:Int!){
  problemsetQuestionList(limit:$limit, skip:$skip, filters:{status: AC}){
    total hasMore
    questions{ frontendQuestionId title titleCn titleSlug difficulty topicTags{ slug name } }
  }
}"""
STATUS_QUERY = "query{ userStatus { isSignedIn userSlug } }"
SUB_LIST_QUERY = """
query($slug:String!,$limit:Int!){
  submissionList(questionSlug:$slug, limit:$limit){
    hasNext
    submissions{ id statusDisplay lang timestamp runtime memory }
  }
}"""
SUB_DETAIL_QUERY = """
query($id:ID!){
  submissionDetail(submissionId:$id){
    id code lang timestamp runtime memory
    question{ questionFrontendId titleSlug translatedTitle }
  }
}"""


class LeetClient:
    def __init__(self, session, csrf):
        self.session = session
        self.csrf = csrf
        self.hits = 0

    def graphql(self, query, variables=None, retries=4):
        payload = json.dumps({"query": query, "variables": variables or {}}).encode("utf-8")
        last_err = None
        for i in range(retries):
            try:
                req = urllib.request.Request(GQL, data=payload, method="POST")
                req.add_header("Content-Type", "application/json")
                req.add_header("Referer", "https://leetcode.cn/")
                req.add_header("Origin", "https://leetcode.cn")
                req.add_header("x-csrftoken", self.csrf)
                req.add_header("Cookie", f"LEETCODE_SESSION={self.session}; csrftoken={self.csrf}")
                req.add_header("User-Agent", "Mozilla/5.0 leetcode-sync")
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                self.hits += 1
                if data.get("errors"):
                    raise RuntimeError("graphql errors: " + json.dumps(data["errors"], ensure_ascii=False)[:400])
                return data["data"]
            except RuntimeError:
                raise                      # schema/业务错误不重试
            except Exception as e:         # 网络/超时重试
                last_err = e
                time.sleep(3 * (i + 1))
        raise RuntimeError(f"网络重试 {retries} 次仍失败: {last_err}")


def load_config():
    if not os.path.exists(CONFIG):
        print("[X] 缺少配置文件 sync/config.ini — 复制 config.example.ini 并粘贴 cookie")
        sys.exit(2)
    cp = configparser.ConfigParser()
    cp.read(CONFIG, encoding="utf-8")
    sess = cp.get("leetcode", "LEETCODE_SESSION", fallback="").strip()
    csrf = cp.get("leetcode", "csrftoken", fallback="").strip()
    if not sess or not csrf:
        print("[X] config.ini 里 LEETCODE_SESSION / csrftoken 为空")
        sys.exit(2)
    return sess, csrf


def load_state():
    if os.path.exists(STATE):
        with open(STATE, encoding="utf-8") as f:
            return json.load(f)
    return {"problems": {}}


def save_state(st):
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1, sort_keys=True)


def safe_name(s):
    s = re.sub(r"[\\/:*?\"<>|]", "·", s)
    s = re.sub(r"\s+", " ", s).strip().strip(".")
    return s[:60]


def pad_id(fid):
    return (fid or "0").zfill(4)


def fid_num(fid):
    """题号转 int 用于排序; 剑指Offer/LCR 等非纯数字题号排到最后不崩。"""
    try:
        return (0, int(fid))
    except (TypeError, ValueError):
        return (1, 0)


def diff_rank(d):
    return {"EASY": 0, "MEDIUM": 1, "HARD": 2}.get(d, 3)


def fetch_solved(cli):
    out, skip = [], 0
    while True:
        data = cli.graphql(SOLVED_QUERY, {"limit": 100, "skip": skip})
        node = data["problemsetQuestionList"]
        for q in node["questions"]:
            out.append(q)
        if not node["hasMore"] or not node["questions"]:
            break
        skip += 100
        time.sleep(0.4)
    return out


def fetch_latest_ac(cli, slug):
    data = cli.graphql(SUB_LIST_QUERY, {"slug": slug, "limit": 20})
    lst = data["submissionList"]["submissions"] or []
    for s in lst:                       # 已按时间倒序, 取第一条 AC
        if s.get("statusDisplay") == "Accepted":
            return s
    return None


def fetch_detail(cli, sub_id):
    data = cli.graphql(SUB_DETAIL_QUERY, {"id": str(sub_id)})
    return data["submissionDetail"]


def build_readme(prob, sub, detail, code_lang):
    tags = "、".join(t["name"] for t in prob["topicTags"][:8]) or "—"
    ts = datetime.fromtimestamp(sub["timestamp"]).strftime("%Y-%m-%d %H:%M")
    fid = prob["frontendQuestionId"]
    slug = prob["titleSlug"]
    diff = DIFF_CN.get(prob["difficulty"], prob["difficulty"])
    runtime = (detail or {}).get("runtime") or sub.get("runtime") or "—"
    memory = (detail or {}).get("memory") or sub.get("memory") or "—"
    lang = code_lang or sub.get("lang") or "—"
    lines = [
        f"# {fid}. {prob.get('titleCn') or prob['title']}",
        "",
        f"- **题号**: {fid}",
        f"- **题目**: [{prob['title']}](https://leetcode.cn/problems/{slug}/description/)",
        f"- **难度**: {diff}",
        f"- **标签**: {tags}",
        f"- **最近 AC**: {ts}",
        f"- **语言**: {lang} | **运行用时**: {runtime} | **内存**: {memory}",
        "",
        f"> 原题链接: https://leetcode.cn/problems/{slug}/",
        "",
        "## 提交记录",
        "",
        "| 时间 | 语言 | 用时 | 内存 |",
        "|---|---|---|---|",
        f"| {ts} | {lang} | {runtime} | {memory} |",
        "",
        "## 思路",
        "",
        "写在 notes.md 里, 本文件是自动生成的, 改了会被覆盖。",
        "",
    ]
    return "\n".join(lines)


NOTES_TEMPLATE = """# {fid}. {cn} — 思路笔记

> 这里的内容完全归你写, 脚本永远不会动这个文件。

## 思路

(写下第一直觉)

## 踩坑

(WA 的原因 / 边界条件)

## 更好的解法

(题解学到的)
"""


def sync_problem(cli, prob, state):
    slug = prob["titleSlug"]
    fid = pad_id(prob["frontendQuestionId"])
    cn = safe_name(prob.get("titleCn") or prob["title"])
    d = os.path.join(REPO, f"{fid}.{cn}")
    rec = state["problems"].get(slug, {})
    last_ts = rec.get("last_ts", 0)
    sub = fetch_latest_ac(cli, slug)
    if not sub:
        print(f"  [!] {fid}.{cn}: 无 AC 提交记录 (可能刚提交还没入索引), 跳过")
        return False
    if int(sub["timestamp"]) <= last_ts and os.path.isdir(d):
        return False                        # 无更新
    os.makedirs(d, exist_ok=True)
    detail = fetch_detail(cli, sub["id"])
    code = (detail or {}).get("code") or ""
    lang = (detail or {}).get("lang") or sub.get("lang") or "txt"
    ext = LANG_EXT.get(lang, "txt")
    if code:
        with open(os.path.join(d, f"solution.{ext}"), "w", encoding="utf-8", newline="\n") as f:
            f.write(code)
    else:
        print(f"  [!] {fid}.{cn}: 拿到 AC 记录但代码为空, 记录时间不锁定, 下次同步重试")
        last_ts = 0                        # 不锁 last_ts → 下次还会重试拉代码
    with open(os.path.join(d, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(build_readme(prob, sub, detail, lang))
    notes = os.path.join(d, "notes.md")
    if not os.path.exists(notes):
        with open(notes, "w", encoding="utf-8", newline="\n") as f:
            f.write(NOTES_TEMPLATE.format(fid=fid, cn=cn))
    state["problems"][slug] = {
        "fid": fid, "title": prob["title"], "titleCn": prob.get("titleCn") or prob["title"],
        "difficulty": prob["difficulty"], "dir": os.path.basename(d),
        "last_ts": int(sub["timestamp"]) if code else 0, "lang": lang,
        "tags": [t["name"] for t in prob["topicTags"]][:8],
    }
    ts_h = datetime.fromtimestamp(sub["timestamp"]).strftime("%Y-%m-%d %H:%M")
    print(f"  [+] {fid}.{cn} ({DIFF_CN.get(prob['difficulty'], prob['difficulty'])}, {lang}) — AC {ts_h}")
    return True


def gen_dashboard(state):
    probs = list(state["problems"].values())
    probs.sort(key=lambda p: (fid_num(p.get("fid")), p["dir"]))
    n = len(probs)
    cnt = {"EASY": 0, "MEDIUM": 0, "HARD": 0}
    for p in probs:
        cnt[p["difficulty"]] = cnt.get(p["difficulty"], 0) + 1
    diff_badge = {"EASY": "🟢", "MEDIUM": "🟡", "HARD": "🔴"}
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    L = [
        "# 🏋️ 力扣刷题记录 (leetcode.cn)",
        "",
        f"**AC 总数**: {n}  🟢 简单 {cnt.get('EASY', 0)} · 🟡 中等 {cnt.get('MEDIUM', 0)} · 🔴 困难 {cnt.get('HARD', 0)}",
        "",
        f"**最近同步**: {now}  · 由 `sync/leetcode_sync.py` 自动维护",
        "",
        "## 📚 题目目录",
        "",
        "| # | 题目 | 难度 | 标签 | 最近 AC | 笔记 |",
        "|---|---|---|---|---|---|",
    ]
    for p in probs:
        ts = datetime.fromtimestamp(p["last_ts"]).strftime("%Y-%m-%d")
        tags = "、".join(p.get("tags", [])[:4])
        name = p.get("titleCn") or p["title"]
        b = diff_badge.get(p["difficulty"], "·")
        L.append(f"| {p['fid']} | [{name}]({p['dir']}) | {b} {DIFF_CN.get(p['difficulty'], p['difficulty'])} | {tags} | {ts} | 📝 |")
    L.append("")
    return "\n".join(L)


def git(*args, check=True):
    r = subprocess.run(["git"] + list(args), cwd=REPO, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and r.returncode != 0:
        print(f"[!] git {' '.join(args)}: {r.stderr.strip()[:300]}")
    return r


def main():
    args = sys.argv[1:]
    dry = "--dry-run" in args
    no_push = "--no-push" in args
    limit = None
    if "--limit" in args:
        limit = int(args[args.index("--limit") + 1])

    sess, csrf = load_config()
    cli = LeetClient(sess, csrf)
    st = load_state()

    me = cli.graphql(STATUS_QUERY)
    s = me["userStatus"]
    if not s.get("isSignedIn"):
        print("[X] cookie 已过期或无效 — 去浏览器 F12 重新复制 LEETCODE_SESSION / csrftoken 到 sync/config.ini")
        sys.exit(2)
    print(f"[i] 已登录: {s.get('userSlug')}")

    solved = fetch_solved(cli)
    print(f"[i] 已通过题目总数: {len(solved)}")
    if limit:
        solved = solved[:limit]
    changed = 0
    for i, prob in enumerate(sorted(solved, key=lambda q: fid_num(q["frontendQuestionId"]))):
        if sync_problem(cli, prob, st):
            changed += 1
        if (i + 1) % 10 == 0:
            print(f"  … 已处理 {i + 1}/{len(solved)}")
        time.sleep(0.35)                    # 对力扣接口温柔一点

    if changed or not os.path.exists(os.path.join(REPO, "README.md")):
        with open(os.path.join(REPO, "README.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(gen_dashboard(st))
    save_state(st)
    print(f"[i] 本次新增/更新 {changed} 题, 共 {len(st['problems'])} 题")

    if dry:
        print("[i] dry-run, 不提交")
        return
    g = git("status", "--porcelain")
    if not g.stdout.strip():
        print("[i] 无变化, 不提交")
        return
    git("add", "-A")
    msg = f"sync: {datetime.now().strftime('%Y-%m-%d %H:%M')} — {changed} 题更新, 共 {len(st['problems'])} 题"
    git("commit", "-m", msg)
    if no_push:
        print("[i] --no-push, 停在本地提交")
        return
    p = git("push", "origin", "HEAD", check=False)
    if p.returncode == 0:
        print("[✓] 已推送到 GitHub")
    else:
        print(f"[X] 推送失败: {p.stderr.strip()[:300]}")
        sys.exit(1)


if __name__ == "__main__":
    main()
