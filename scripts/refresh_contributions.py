"""Refresh the public upstream contribution snapshot using GitHub Search."""
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import json
import subprocess
from urllib.parse import quote
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SCOPE = "author:qiyuhuating -user:qiyuhuating is:public -repo:WatchTestCs/smart-elderly-watch-management"
FEATURED = (
    ("util-linux/util-linux", "util-linux", 4687, "Linux 基础工具：保留挂载工具的 \x60AT_SECURE\x60 安全策略"),
    ("radareorg/radare2", "radare2", 27435, "二进制分析：支配树区间的惰性构建"),
    ("AFLplusplus/AFLplusplus", "AFL++", 2909, "模糊测试：QASan 对不透明 \x60FILE\x60 类型的 libc 兼容性"),
    ("uutils/coreutils", "uutils/coreutils", 15716, "Rust 基础命令行工具：保留标准输入参数语义"),
    ("rustfs/rustfs", "RustFS", 9486, "S3 兼容对象存储：限制策略通配符匹配的最坏情况开销"),
)


def search(kind):
    pages = json.loads(subprocess.check_output([
        "gh", "api", "--paginate", "--slurp", "-X", "GET", "search/issues",
        "-f", f"q={SCOPE} is:{kind}", "-f", "per_page=100",
        "-f", "sort=created", "-f", "order=asc",
    ], encoding="utf-8"))
    total = pages[0]["total_count"]
    items = [item for page in pages for item in page["items"]]
    if (total > 1000 or any(p["incomplete_results"] or p["total_count"] != total for p in pages)
            or len(items) != total or len({i["id"] for i in items}) != total):
        raise RuntimeError(f"Incomplete or inconsistent {kind} search; snapshot not updated")
    return items


def repo(item):
    return item["repository_url"].split("/repos/", 1)[1].lower()


def link(label, query):
    return f"[{label}](https://github.com/search?type=issues&q={quote(SCOPE + ' ' + query, safe='')})"


def svg(stats, dark, date):
    total, merged, opened, closed, repos, issues, merged_repos = stats
    bg, fg, muted, line, accent, active, inactive = (
        ("#11171b", "#e8ecea", "#a2b0ae", "#30403e", "#82b9ad", "#7696b1", "#88908f")
        if dark else
        ("#f5f7f5", "#23332f", "#52655f", "#c4d4cc", "#427c6d", "#6687a5", "#8b9691")
    )
    cells = "".join(
        f'<text x="{x}" y="66" font-size="36" font-weight="600">{value}</text>'
        f'<text x="{x}" y="87" font-size="11" letter-spacing=".8" fill="{muted}">{label}</text>'
        for x, value, label in zip((28, 244, 460, 676),
            (total, merged, repos, issues),
            ("PULL REQUESTS", "MERGED", "PR REPOSITORIES", "ISSUES"))
    )
    segments = []
    x = 28.0
    for value, color in ((merged, accent), (opened, active), (closed, inactive)):
        width = 824 * value / max(total, 1)
        segments.append(f'<rect x="{x:.3f}" y="111" width="{width:.3f}" height="6" fill="{color}"/>')
        x += width
    desc = f"{total} PRs: {merged} merged, {opened} open, {closed} closed unmerged; {repos} PR repositories, {issues} issues, {merged_repos} merged PR repositories."
    result = f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="174" viewBox="0 0 880 174" role="img" aria-labelledby="t d">
<title id="t">Public upstream contributions</title><desc id="d">{desc}</desc>
<rect x=".5" y=".5" width="879" height="173" rx="10" fill="{bg}" stroke="{line}"/>
<g font-family="system-ui,-apple-system,Segoe UI,sans-serif" fill="{fg}">
<text x="28" y="26" font-size="11" letter-spacing="1.8" fill="{muted}">PUBLIC UPSTREAM / CONTRIBUTIONS</text>
<text x="852" y="26" font-size="11" text-anchor="end" fill="{muted}">{date} UTC</text>
{cells}
<path d="M223 37V88M439 37V88M655 37V88" stroke="{line}"/>
<defs><clipPath id="bar"><rect x="28" y="111" width="824" height="6" rx="3"/></clipPath></defs>
<g clip-path="url(#bar)">{"".join(segments)}</g>
<g font-size="12" fill="{muted}">
<circle cx="32" cy="139" r="4" fill="{accent}"/><text x="44" y="143">{merged} merged</text>
<circle cx="240" cy="139" r="4" fill="{active}"/><text x="252" y="143">{opened} open</text>
<circle cx="448" cy="139" r="4" fill="{inactive}"/><text x="460" y="143">{closed} closed unmerged</text>
<text x="852" y="143" text-anchor="end">{merged_repos} repos with merges</text>
</g></g></svg>
'''
    ElementTree.fromstring(result)
    return result


def main():
    prs, issues = search("pr"), search("issue")
    merged = [p for p in prs if p["pull_request"]["merged_at"] is not None]
    opened = sum(p["state"] == "open" for p in prs)
    closed = sum(p["state"] == "closed" and p["pull_request"]["merged_at"] is None for p in prs)
    counts = Counter(repo(p) for p in merged)
    if len(merged) + opened + closed != len(prs):
        raise RuntimeError("Inconsistent PR states")
    merged_keys = {(repo(p), p["number"]) for p in merged}
    rows = []
    for name, label, number, description in FEATURED:
        if (name.lower(), number) not in merged_keys:
            raise RuntimeError(f"Featured PR not verified as merged: {name}#{number}")
        rows.append(f"| [{label}](https://github.com/{name}) | {description} | [#{number}](https://github.com/{name}/pull/{number}) | {counts[name.lower()]} |")
    stats = (len(prs), len(merged), opened, closed, len({repo(p) for p in prs}), len(issues), len(counts))
    total, m, o, c, repos, issue_count, merged_repos = stats
    date = datetime.now(timezone.utc).date().isoformat()
    alt = f"外部贡献：{total} 个 PR，{m} 个已合并，{o} 个开放，{c} 个关闭未合并，{repos} 个 PR 仓库，{issue_count} 个 Issue"
    url = "https://github.com/search?type=issues&q=" + quote(SCOPE + " is:pr", safe="")
    links = " · ".join(link(label, query) for label, query in (
        ("全部 PR", "is:pr"), ("已合并", "is:pr is:merged"), ("开放中", "is:pr is:open"),
        ("关闭未合并", "is:pr is:closed is:unmerged"), ("Issues", "is:issue")))
    block = f'''<a href="{url}">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/contributions-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/contributions-light.svg">
    <img src="./assets/contributions-light.svg" width="880" alt="{alt}">
  </picture>
</a>

{links}

<sub>统计快照：{date} UTC · [自动更新记录](https://github.com/qiyuhuating/qiyuhuating/actions/workflows/contributions.yml) · 仅统计本人提交的非本人所有公开仓库，排除长期协作项目 Suining；仓库数按 PR 目标仓库去重。已合并 PR 涉及 {merged_repos} 个仓库。GitHub 搜索存在索引延迟。</sub>

### 代表性已合并贡献

| 上游项目 | 修复内容 | 代表 PR | 已合并 PR |
| :--- | :--- | :--- | ---: |
{chr(10).join(rows)}

[GitHub 贡献日历](https://github.com/qiyuhuating#js-contribution-activity) · [Suining 协作记录](https://github.com/WatchTestCs/smart-elderly-watch-management/pulls?q=is%3Apr+author%3Aqiyuhuating)'''
    path = ROOT / "README.md"
    original = path.read_text(encoding="utf-8")
    start, end = "<!-- contributions:start -->", "<!-- contributions:end -->"
    if original.count(start) != 1 or original.count(end) != 1:
        raise RuntimeError("Expected exactly one generated contribution block")
    left, rest = original.split(start)
    _, right = rest.split(end)
    readme = left + start + "\n" + block + "\n" + end + right
    # Build and validate every output before changing any tracked file.
    outputs = {path: readme, **{ROOT / "assets" / f"contributions-{theme}.svg": svg(stats, theme == "dark", date) for theme in ("light", "dark")}}
    for target, value in outputs.items():
        if target.read_text(encoding="utf-8") != value:
            target.write_text(value, encoding="utf-8", newline="\n")
    print(json.dumps(dict(zip(("prs", "merged", "open", "closed_unmerged", "pr_repositories", "issues", "merged_repositories"), stats))))


if __name__ == "__main__":
    main()
