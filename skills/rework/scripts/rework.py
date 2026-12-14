#!/usr/bin/env python3
"""모든 Claude Code 세션 기록에서 '사용자가 AI 결과를 고치게 한 순간'을 찾아 rework.md에 남긴다.

1. 후보 추리기: ~/.claude/projects/*/*.jsonl 에서 사람 입력 + 바로 앞 AI 답변 끝부분을 묶는다.
2. 분류: claude -p 로 되돌림만 골라 단계·원인·옮길 곳을 붙인다.
3. 기록: rework.md 에 행을, daily.md 에 날짜별 비율을 붙인다.

사용: rework.py [--hours 24 | --all] [--dry-run] | --pending | --mark-retro | --rebuild-daily
결과 파일은 모두 ~/.claude/devlife/rework/ 에 쌓인다. 빼고 싶은 세션 폴더는 같은 곳의
exclude.txt 에 폴더 이름 일부를 한 줄에 하나씩 적는다.
"""
import argparse
import collections
import datetime
import glob
import json
import os
import re
import shutil
import subprocess
import sys

HOME = os.path.expanduser("~")
BASE = os.path.join(HOME, ".claude/devlife/rework")
PROJECTS = os.path.join(HOME, ".claude/projects")
REWORK_MD = os.path.join(BASE, "rework.md")
DAILY_MD = os.path.join(BASE, "daily.md")
STATE = os.path.join(BASE, "state.json")
EXCLUDE_FILE = os.path.join(BASE, "exclude.txt")
PROMPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "classify-prompt.md")
CLAUDE = shutil.which("claude") or os.path.join(HOME, ".local/bin/claude")
CHUNK = 30

# 임시 폴더 세션은 사람의 판단이 아니므로 뺀다. 자동 실행 세션은 exclude.txt 에 더한다
DEFAULT_EXCLUDE = ("-private-tmp-", "-private-var-folders-", "-tmp-")
SKIP_PREFIXES = ("<", "This session is being continued", "[Request interrupted", "Base directory for this skill",
                 "Another Claude session sent a message", "(Re-invocation of", "Caveat:")
APPROVAL = re.compile(
    r"^(ㅇㅇ|ㅇ|응|네|넵|예|ok|okay|좋아|좋아요|진행|진행해|진행해줘|계속|계속 진행해줘|계속진행해줘|이어서 진행해줘|고고|go|yes|y|그래|맞아|ㄱ|ㄱㄱ|"
    r"바로 해줘|바로해줘|해줘|실행해|적용해줘|생성해|생성해줘|만들어줘|작성해줘|커밋해줘|푸쉬해줘|push해줘|push 해줘|commit and push|"
    r"응 진행해|응 진행해줘|응 만들어줘|[a-d1-4]|[A-D]로 가자)[.!~ ]*$", re.I)
WORK_SKILLS = ("plan-creator", "develop-flow", "tdd-agent-team", "tdd-subagent")
TICKET = re.compile(r"[A-Z][A-Z0-9]+-\d+")


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(it.get("text", "") for it in content if it.get("type") == "text")
    return ""


def is_human(entry):
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain"):
        return False
    content = entry.get("message", {}).get("content")
    if isinstance(content, list) and any(it.get("type") == "tool_result" for it in content):
        return False
    text = text_of(content).strip()
    return bool(text) and not text.startswith(SKIP_PREFIXES)


def launched_skill(entry):
    content = entry.get("message", {}).get("content")
    if entry.get("type") != "user" or not isinstance(content, list):
        return None
    for it in content:
        if it.get("type") == "tool_result":
            found = re.search(r"Launching skill: (?:[\w-]+:)?([\w-]+)", str(it.get("content")))
            if found:
                return found.group(1)
    return None


def exclude_dirs():
    extra = []
    if os.path.exists(EXCLUDE_FILE):
        extra = [it.strip() for it in open(EXCLUDE_FILE) if it.strip() and not it.startswith("#")]
    return DEFAULT_EXCLUDE + tuple(extra)


def collect(since, processed):
    candidates, work, orders = [], collections.Counter(), collections.Counter()
    excluded = exclude_dirs()
    for path in glob.glob(os.path.join(PROJECTS, "*", "*.jsonl")):
        folder = os.path.basename(os.path.dirname(path))
        if any(it in folder for it in excluded):
            continue
        if since and datetime.datetime.fromtimestamp(os.path.getmtime(path)) < since:
            continue
        last_ai = ""
        with open(path, errors="ignore") as lines:
            for line in lines:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                stamp = entry.get("timestamp")
                if not stamp:
                    continue
                at = datetime.datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone().replace(tzinfo=None)
                in_window = since is None or at >= since
                skill = launched_skill(entry)
                if skill in WORK_SKILLS and in_window:
                    work[at.date().isoformat()] += 1
                if entry.get("type") == "assistant" and not entry.get("isSidechain"):
                    said = text_of(entry.get("message", {}).get("content")).strip()
                    if said:
                        last_ai = said
                    continue
                if not is_human(entry) or not in_window:
                    continue
                orders[at.date().isoformat()] += 1
                if not last_ai:
                    continue
                uid = entry.get("uuid")
                said = text_of(entry["message"]["content"]).strip()
                if uid in processed or APPROVAL.match(said) or len(said) <= 3:
                    continue
                branch = entry.get("gitBranch") or ""
                ticket = TICKET.search(branch) or TICKET.search(said)
                candidates.append({
                    "id": uid,
                    "date": at.date().isoformat(),
                    "repo": os.path.basename(entry.get("cwd") or folder),
                    "ticket": ticket.group(0) if ticket else "-",
                    "ai_before": last_ai[-700:],
                    "user": said[:500],
                })
    return candidates, work, orders


def classify(chunk):
    payload = json.dumps([{k: it[k] for k in ("id", "ai_before", "user")} for it in chunk], ensure_ascii=False)
    with open(PROMPT) as f:
        prompt = f.read()
    done = subprocess.run(
        [CLAUDE, "-p", "--model", "sonnet", "--tools", "", "--setting-sources", "project",
         "--no-session-persistence", "--output-format", "text"],
        input=prompt + "\n\n```json\n" + payload + "\n```\n", capture_output=True, text=True, timeout=600,
        cwd=BASE)
    if done.returncode != 0:
        raise RuntimeError(done.stderr.strip()[:500])
    if "END" not in done.stdout:  # 빈 출력이 '되돌림 0건'인지 실패인지 가린다
        raise RuntimeError("분류 결과에 END가 없음: " + done.stdout.strip()[:200])
    found = {}
    for line in done.stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            item = json.loads(line)
        except ValueError:
            continue
        if item.get("id"):
            found[item["id"]] = item
    return found


def cell(value):
    return str(value).replace("|", "/").replace("\n", " ").strip()


def append_rows(rows):
    if not os.path.exists(REWORK_MD):
        with open(REWORK_MD, "w") as f:
            f.write("# 되돌림 기록\n\n자동 분류 결과다. 주 1회 훑어보고 잘못 분류된 줄은 고친다.\n\n"
                    "| 날짜 | 저장소 | 티켓 | 단계 | 무엇 | 원인 | 옮길 곳 | 사용자 말 |\n"
                    "|---|---|---|---|---|---|---|---|\n")
    with open(REWORK_MD, "a") as f:
        for row in sorted(rows, key=lambda it: it["date"]):
            f.write("| " + " | ".join(cell(row[k]) for k in
                                        ("date", "repo", "ticket", "stage", "what", "cause", "move_to", "quote")) + " |\n")


def read_rows():
    rows = []
    if os.path.exists(REWORK_MD):
        for line in open(REWORK_MD):
            cols = [it.strip() for it in line.strip().strip("|").split("|")]
            if len(cols) == 8 and re.match(r"\d{4}-\d{2}-\d{2}", cols[0]):
                rows.append({"date": cols[0], "cause": cols[5]})
    return rows


def print_pending(state):
    """지난 회고 이후 rework.md 행을 그대로 출력한다."""
    since = state.get("last_retro", "")
    print(f"지난 회고: {since or '없음'}")
    print("| 날짜 | 저장소 | 티켓 | 단계 | 무엇 | 원인 | 옮길 곳 | 사용자 말 |")
    count = 0
    if os.path.exists(REWORK_MD):
        for line in open(REWORK_MD):
            day = line.strip().strip("|").split("|")[0].strip()
            if re.match(r"\d{4}-\d{2}-\d{2}$", day) and day > since:
                print(line.rstrip())
                count += 1
    print(f"행 {count}개")


def write_daily(orders, work, rows, fresh=False):
    """날짜 → [지시, 스킬 실행, 되돌림, 요구사항 변경]. fresh가 아니면 기존 표에 더한다."""
    table = {}
    if not fresh and os.path.exists(DAILY_MD):
        for line in open(DAILY_MD):
            cols = [it.strip() for it in line.strip().strip("|").split("|")]
            if len(cols) == 6 and re.match(r"\d{4}-\d{2}-\d{2}", cols[0]):
                table[cols[0]] = [int(cols[1]), int(cols[2]), int(cols[3]), int(cols[4])]
    for day, count in orders.items():
        table.setdefault(day, [0, 0, 0, 0])[0] += count
    for day, count in work.items():
        table.setdefault(day, [0, 0, 0, 0])[1] += count
    for row in rows:
        stat = table.setdefault(row["date"], [0, 0, 0, 0])
        stat[3 if row["cause"] == "요구사항 변경" else 2] += 1
    with open(DAILY_MD, "w") as f:
        f.write("# 날짜별 되돌린 비율\n\n지시 = 사람이 입력한 수(승인 포함). 스킬 실행 = plan-creator·develop-flow·tdd 스킬 실행 수.\n"
                "비율 = 되돌림 ÷ 지시 (요구사항 변경 제외).\n\n"
                "| 날짜 | 지시 | 스킬 실행 | 되돌림 | 요구사항 변경 | 비율 |\n|---|---|---|---|---|---|\n")
        for day in sorted(table):
            ordered, delegated, rework, changed = table[day]
            ratio = f"{rework / ordered:.0%}" if ordered else "-"
            f.write(f"| {day} | {ordered} | {delegated} | {rework} | {changed} | {ratio} |\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--hours", type=int, default=24)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--rebuild-daily", action="store_true", help="전체 기록과 rework.md로 daily.md를 새로 만든다")
    parser.add_argument("--pending", action="store_true", help="지난 회고 이후 rework.md 행을 출력한다")
    parser.add_argument("--mark-retro", action="store_true", help="오늘을 마지막 회고 날짜로 남긴다")
    args = parser.parse_args()
    os.makedirs(BASE, exist_ok=True)
    state = json.load(open(STATE)) if os.path.exists(STATE) else {"processed": []}

    if args.pending:
        print_pending(state)
        return
    if args.mark_retro:
        state["last_retro"] = datetime.date.today().isoformat()
        json.dump(state, open(STATE, "w"))
        print(f"회고 날짜 {state['last_retro']} 기록")
        return

    if args.rebuild_daily:
        _, work, orders = collect(None, set())
        write_daily(orders, work, read_rows(), fresh=True)
        print("daily.md 다시 만듦")
        return

    processed = set(state["processed"])
    now = datetime.datetime.now()
    if args.all:
        since = None
    elif state.get("last_run"):  # 지난 실행 이후만 본다. 맥이 잠들어 실행이 늦어져도 빠지거나 겹치는 구간이 없다
        since = datetime.datetime.fromisoformat(state["last_run"])
    else:
        since = now - datetime.timedelta(hours=args.hours)
    candidates, work, orders = collect(since, processed)
    print(f"후보 {len(candidates)}개, 맡긴 작업 {sum(work.values())}개")
    if args.dry_run:
        return

    rows = []
    for start in range(0, len(candidates), CHUNK):
        chunk = candidates[start:start + CHUNK]
        try:
            found = classify(chunk)
        except Exception as error:  # 한 묶음이 실패해도 나머지는 진행하고, 실패한 묶음은 다음 실행에서 다시 본다
            print(f"분류 실패 ({start}~): {error}", file=sys.stderr)
            continue
        for it in chunk:
            hit = found.get(it["id"])
            if hit and hit.get("rework"):
                rows.append({**it, "stage": hit.get("stage", "-"), "what": hit.get("what", "-"),
                             "cause": hit.get("cause", "-"), "move_to": hit.get("move_to", "-"),
                             "quote": it["user"][:80]})
            processed.add(it["id"])
        print(f"분류 {min(start + CHUNK, len(candidates))}/{len(candidates)}")
        state["processed"] = sorted(processed)
        json.dump(state, open(STATE, "w"))

    append_rows(rows)
    write_daily(orders, work, rows)
    state["last_run"] = now.isoformat(timespec="seconds")
    json.dump(state, open(STATE, "w"))
    print(f"되돌림 {len(rows)}개 기록")


if __name__ == "__main__":
    main()
