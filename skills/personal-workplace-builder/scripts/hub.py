"""Offline workplace index. Only the coordinator writes the registry."""
import argparse
import json
import os
import re
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "center.html"


def save(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent,
                                     delete=False) as f:
        f.write(content)
    os.replace(f.name, path)


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def identifier(value):
    if not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", value):
        raise ValueError("项目标识请用小写英文开头，可含数字与短横线，最长 64 字符")
    return value


def entry_uri(entry):
    if entry.lower().startswith(("https://", "http://")):
        url = urlsplit(entry)
        if not url.hostname or url.username is not None or url.password is not None:
            raise ValueError("请提供不含登录信息的入口")
        return entry
    path = Path(entry).expanduser().resolve(strict=True)
    if not path.is_file() or path.suffix.lower() not in (".htm", ".html"):
        raise ValueError("请提供 HTML 入口、启动说明页或 Web 地址")
    return path.as_uri()


def snapshot(home, key, source):
    source = source.expanduser().resolve(strict=True)
    dest = (home / "backups" / key).resolve()
    if not source.is_dir() or dest == source or source in dest.parents:
        raise ValueError("请选择独立的数据目录，不能包含备份目录")
    files = []
    for p in source.rglob("*"):
        if p.is_symlink() or getattr(p, "is_junction", lambda: False)() or not p.resolve().is_relative_to(source):
            raise ValueError("请先单独处理链接目录或文件")
        if p.is_file():
            files.append(p)
    if not files:
        raise ValueError("数据目录为空")
    dest.mkdir(parents=True, exist_ok=True)
    out = dest / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + ".zip")
    with zipfile.ZipFile(out, "x", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, p.relative_to(source))
    with zipfile.ZipFile(out) as z:
        if z.testzip() is not None:
            raise ValueError("备份完整性检查失败")
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--home", type=Path, default=os.getenv("PWB_HOME") or Path.home() / "PersonalWorkplaces")
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("init")
    sub.add_parser("refresh")
    reg = sub.add_parser("register")
    reg.add_argument("id", type=identifier)
    for key in ("name", "category", "version", "entry", "data"):
        reg.add_argument("--" + key, required=True)
    reg.add_argument("--update", action="store_true")
    backup = sub.add_parser("backup")
    backup.add_argument("id", type=identifier)
    backup.add_argument("source", type=Path)
    args = parser.parse_args()
    home = args.home.expanduser().resolve()
    if args.action == "backup":
        print(snapshot(home, args.id, args.source))
        return
    db = home / "registry.json"
    index = home / "index.html"
    prefs = home / "preferences.json"
    if not db.exists() and (index.exists() or args.action != "init"):
        raise ValueError("未找到注册表，请先在专用空目录运行 init 或恢复原注册表")
    records = json.loads(db.read_text(encoding="utf-8-sig")) if db.exists() else {}
    if not isinstance(records, dict):
        raise ValueError("注册表格式不正确")
    if args.action == "register":
        if (args.id in records) != args.update:
            raise ValueError("请核对标识，更新已有项目时加 --update，新建时省略")
        records[args.id] = dict(id=args.id, name=args.name, category=args.category,
                                version=args.version, entry=entry_uri(args.entry),
                                data=args.data, updated=datetime.now(timezone.utc).isoformat())
    encoded = dump(list(records.values())).replace("<", "\\u003c")
    page = TEMPLATE.read_text(encoding="utf-8").replace("__WORKPLACES__", encoded)
    if not prefs.exists():
        save(prefs, dump(dict(personal={}, domains={})))
    (home / "projects").mkdir(exist_ok=True, parents=True)
    if not db.exists() or args.action == "register":
        save(db, dump(records))
    save(index, page)
    print(index)


if __name__ == "__main__":
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except (ValueError, OSError, zipfile.BadZipFile) as exc:
        raise SystemExit(str(exc))
