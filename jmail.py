#!/usr/bin/env python3
"""
jmail.py - CLI tool to search and explore Jeffrey Epstein's emails via jmail.world

Uses the public jmail.world API to search emails, read threads, browse inbox,
and explore documents from the EFTA releases.

Usage:
    python jmail.py search "query"          Search emails
    python jmail.py read EFTA01454648       Read a full email thread
    python jmail.py inbox [page]            Browse inbox
    python jmail.py sent [page]             Browse sent emails
    python jmail.py starred [page]          Browse starred emails
    python jmail.py suggest "query"         Get document suggestions
    python jmail.py popular                 Show popular searches
    python jmail.py stats                   Show archive statistics
    python jmail.py person "name"           Search for a person
"""

import argparse
import json
import sys
import textwrap
import time
from html import unescape
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from urllib.parse import quote, urlencode

BASE_URL = "https://jmail.world"
HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "jmail-cli/1.0",
}
MAX_RETRIES = 3
RETRY_BACKOFF = 1.0


def _request(method, path, data=None):
    """Make an HTTP request to the jmail API with retry logic."""
    url = f"{BASE_URL}{path}"
    body = json.dumps(data).encode() if data else None

    for attempt in range(MAX_RETRIES + 1):
        try:
            req = Request(url, data=body, headers=HEADERS, method=method)
            with urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode())
        except HTTPError as e:
            if e.code == 429 and attempt < MAX_RETRIES:
                wait = RETRY_BACKOFF * (2 ** attempt)
                print(f"  Rate limited, retrying in {wait:.0f}s...", file=sys.stderr)
                time.sleep(wait)
                continue
            raise
        except URLError as e:
            if attempt < MAX_RETRIES:
                wait = RETRY_BACKOFF * (2 ** attempt)
                print(f"  Connection error, retrying in {wait:.0f}s...", file=sys.stderr)
                time.sleep(wait)
                continue
            raise


def _get(path):
    return _request("GET", path)


def _post(path, data):
    return _request("POST", path, data)


def _strip_html(text):
    """Remove HTML tags from text."""
    import re
    text = unescape(text)
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    return text.strip()


def _wrap(text, width=80, indent="  "):
    """Wrap text for terminal display."""
    lines = []
    for paragraph in text.split("\n"):
        if paragraph.strip():
            lines.extend(textwrap.wrap(paragraph, width=width, initial_indent=indent, subsequent_indent=indent))
        else:
            lines.append("")
    return "\n".join(lines)


def _format_separator(char="─", width=80):
    return char * width


# ── Commands ──────────────────────────────────────────────────────────────────


def cmd_search(query, limit=15, source="all", page=1, after=None, before=None):
    """Search emails by keyword."""
    payload = {"query": query, "limit": limit, "page": page, "source": source}
    if after:
        payload["after"] = after
    if before:
        payload["before"] = before

    data = _post("/api/emails/search", payload)
    results = data.get("results", [])

    if not results:
        print("No results found.")
        return

    print(f"\n  Search results for: \"{query}\"  ({len(results)} results)\n")
    print(_format_separator())

    for i, r in enumerate(results, 1):
        thread = r["thread"]
        matched = r.get("matchedEmail", {})
        doc_id = thread["doc_id"]
        subject = thread.get("subject", "(no subject)")
        sender = thread.get("latest_sender_name", "Unknown")
        date = thread.get("formatted_date", "")
        count = thread.get("count", 1)
        stars = thread.get("starCount", 0)
        redacted = thread.get("isRedacted", False)
        preview = _strip_html(thread.get("preview", ""))

        flags = []
        if redacted:
            flags.append("[REDACTED]")
        if thread.get("attachments", 0) > 0:
            flags.append(f"[{thread['attachments']} attachments]")

        print(f"  {i}. {subject}")
        print(f"     From: {sender}  |  Date: {date}  |  Msgs: {count}  |  Stars: {stars}")
        if flags:
            print(f"     {' '.join(flags)}")
        if preview:
            print(f"     {preview[:120]}{'...' if len(preview) > 120 else ''}")
        print(f"     ID: {doc_id}  |  URL: {BASE_URL}/thread/{doc_id}")
        print()

    print(_format_separator())
    print(f"  Tip: Use 'jmail.py read {results[0]['thread']['doc_id']}' to read a full thread")


def cmd_read(doc_id):
    """Read a full email thread."""
    data = _get(f"/api/threads/{doc_id}")
    thread = data.get("thread", {})
    messages = thread.get("messages", [])
    star_counts = data.get("starCounts", {})

    if not messages:
        print(f"No thread found for {doc_id}")
        return

    subject = thread.get("subject", "(no subject)")
    participants = thread.get("participants", [])
    count = thread.get("count", 0)

    print(f"\n{'═' * 80}")
    print(f"  Subject: {subject}")
    print(f"  Participants: {', '.join(participants)}")
    print(f"  Messages: {count}")
    print(f"  URL: {BASE_URL}/thread/{doc_id}")
    print(f"{'═' * 80}\n")

    for msg in messages:
        msg_id = msg.get("id", "")
        sender = msg.get("sender_name", msg.get("sender", "Unknown"))
        sender_email = msg.get("sender_email", "")
        to = msg.get("to_recipients", [])
        cc = msg.get("cc_recipients", [])
        date = msg.get("formatted_date", "")
        time_str = msg.get("formatted_time", "")
        content = msg.get("content_markdown", "")
        is_epstein = msg.get("is_from_epstein", False)
        redacted = msg.get("isRedacted", False)
        stars = star_counts.get(msg_id, 0)
        account = msg.get("account_email", "")
        drop = msg.get("email_drop_id", "")

        print(_format_separator("─"))
        sender_line = f"  From: {sender}"
        if sender_email and sender_email != sender:
            sender_line += f" <{sender_email}>"
        if is_epstein:
            sender_line += "  [EPSTEIN]"
        print(sender_line)

        if to:
            print(f"  To: {', '.join(to)}")
        if cc:
            print(f"  Cc: {', '.join(cc)}")
        print(f"  Date: {date} {time_str}")
        if stars:
            print(f"  Stars: {stars}")
        if redacted:
            print(f"  [REDACTED CONTENT]")
        if drop:
            print(f"  Source: {drop}")
        print()

        if content:
            print(_wrap(content))
        else:
            print("  (no content)")
        print()

    print(_format_separator("═"))


def cmd_inbox(page=1, source="all", limit=20):
    """Browse the inbox."""
    data = _get(f"/api/thread-counts?source={source}")
    total = data.get("inbox", 0)

    print(f"\n  Inbox ({total} total threads)\n")

    # The inbox is served via server-rendered pages; we can use search with empty/common query
    # or fetch the main page threads. Let's use a broad search approach.
    payload = {"query": "", "limit": limit, "page": page, "source": source}
    try:
        results = _post("/api/emails/search", payload)
        threads = results.get("results", [])
    except Exception:
        threads = []

    if not threads:
        print("  Use 'search' to find specific emails, or browse at https://jmail.world")
        return

    print(_format_separator())
    for i, r in enumerate(threads, 1 + (page - 1) * limit):
        thread = r["thread"]
        subject = thread.get("subject", "(no subject)")
        sender = thread.get("latest_sender_name", "Unknown")
        date = thread.get("formatted_date", "")
        doc_id = thread["doc_id"]
        count = thread.get("count", 1)
        print(f"  {i:3}. [{date:>12}] {sender[:20]:<20} {subject[:50]}")
        print(f"       ID: {doc_id}  (msgs: {count})")
    print(_format_separator())


def cmd_stats():
    """Show archive statistics."""
    data = _get("/api/thread-counts?source=all")
    print(f"\n  Jmail Archive Statistics")
    print(_format_separator())
    print(f"  Inbox threads:      {data.get('inbox', 0):,}")
    print(f"  Sent threads:       {data.get('sent', 0):,}")
    print(f"  Starred threads:    {data.get('starred', 0):,}")
    print(f"  Unredacted threads: {data.get('unredactions', 0):,}")
    print(_format_separator())
    print(f"\n  Data sources: DOJ releases, House Oversight Committee (Nov 2025)")
    print(f"  Website: {BASE_URL}")


def cmd_suggest(query):
    """Get document suggestions for a query."""
    data = _get(f"/api/documents/suggest?q={quote(query)}")
    results = data.get("results", [])

    if not results:
        print("No suggestions found.")
        return

    print(f"\n  Document suggestions for: \"{query}\"\n")
    print(_format_separator())
    for item in results:
        if isinstance(item, list):
            dtype, doc_id, filename, folder = item[0], item[1], item[2], item[3] if len(item) > 3 else ""
            type_label = {"d": "Document", "e": "Email", "p": "Photo"}.get(dtype, dtype)
            print(f"  [{type_label:>8}] {doc_id:<30} {filename}")
            if folder:
                print(f"            Folder: {folder}")
        elif isinstance(item, dict):
            print(f"  {item.get('id', 'unknown')}: {item.get('filename', '')}")
            if item.get('description'):
                print(f"    {item['description'][:100]}")
    print(_format_separator())


def cmd_popular():
    """Show popular/notable documents from the archive."""
    data = _get("/api/command-palette/popular")
    items = data.get("items", data) if isinstance(data, dict) else data

    print(f"\n  Popular Documents\n")
    print(_format_separator())
    if isinstance(items, list):
        for item in items[:25]:  # Limit output
            if isinstance(item, list) and len(item) >= 3:
                dtype, doc_id, filename = item[0], item[1], item[2]
                folder = item[3] if len(item) > 3 else ""
                type_label = {"d": "Doc", "e": "Email", "p": "Photo"}.get(dtype, dtype)
                print(f"  [{type_label:>5}] {filename:<40} ({folder})")
                print(f"         ID: {doc_id}")
            elif isinstance(item, dict):
                print(f"  - {item.get('query', item.get('name', str(item)))}")
            else:
                print(f"  - {item}")
    print(_format_separator())


def cmd_person(name):
    """Search for a specific person in the archive."""
    # Search emails mentioning this person
    cmd_search(name)


# ── Interactive Mode ──────────────────────────────────────────────────────────


def interactive():
    """Run in interactive mode."""
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                         JMAIL - Epstein Email Explorer                      ║
║                                                                              ║
║  Commands:                                                                   ║
║    search <query>     Search emails by keyword                               ║
║    read <doc_id>      Read a full email thread                               ║
║    stats              Show archive statistics                                ║
║    suggest <query>    Get document suggestions                               ║
║    popular            Show popular searches                                  ║
║    help               Show this help                                         ║
║    quit               Exit                                                   ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")

    while True:
        try:
            user_input = input("jmail> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if not user_input:
            continue

        parts = user_input.split(maxsplit=1)
        command = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ""

        try:
            if command in ("q", "quit", "exit"):
                print("Bye!")
                break
            elif command in ("h", "help"):
                interactive()
                return
            elif command in ("s", "search"):
                if not arg:
                    print("Usage: search <query>")
                else:
                    cmd_search(arg)
            elif command in ("r", "read"):
                if not arg:
                    print("Usage: read <doc_id>")
                else:
                    cmd_read(arg)
            elif command == "stats":
                cmd_stats()
            elif command == "suggest":
                cmd_suggest(arg or "")
            elif command == "popular":
                cmd_popular()
            elif command == "inbox":
                page = int(arg) if arg else 1
                cmd_inbox(page)
            elif command == "person":
                if not arg:
                    print("Usage: person <name>")
                else:
                    cmd_person(arg)
            else:
                # Treat as a search query
                cmd_search(user_input)
        except HTTPError as e:
            print(f"  API error: {e.code} {e.reason}", file=sys.stderr)
        except URLError as e:
            print(f"  Connection error: {e.reason}", file=sys.stderr)
        except Exception as e:
            print(f"  Error: {e}", file=sys.stderr)


# ── Main ──────────────────────────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(
        description="Search and explore Jeffrey Epstein's emails via jmail.world",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            Examples:
              %(prog)s search "Deutsche Bank"
              %(prog)s read EFTA01454648
              %(prog)s stats
              %(prog)s suggest "flight"
              %(prog)s popular
              %(prog)s                          (interactive mode)
        """),
    )

    sub = parser.add_subparsers(dest="command")

    # search
    p_search = sub.add_parser("search", help="Search emails by keyword")
    p_search.add_argument("query", help="Search query")
    p_search.add_argument("-n", "--limit", type=int, default=15, help="Max results (default: 15)")
    p_search.add_argument("-p", "--page", type=int, default=1, help="Page number")
    p_search.add_argument("--source", default="all", choices=["all", "doj", "house"], help="Data source filter")
    p_search.add_argument("--after", help="Filter emails after date (YYYY-MM-DD)")
    p_search.add_argument("--before", help="Filter emails before date (YYYY-MM-DD)")

    # read
    p_read = sub.add_parser("read", help="Read a full email thread")
    p_read.add_argument("doc_id", help="Document ID (e.g. EFTA01454648)")

    # inbox
    p_inbox = sub.add_parser("inbox", help="Browse inbox")
    p_inbox.add_argument("page", nargs="?", type=int, default=1, help="Page number")

    # sent
    p_sent = sub.add_parser("sent", help="Browse sent emails")
    p_sent.add_argument("page", nargs="?", type=int, default=1, help="Page number")

    # starred
    p_starred = sub.add_parser("starred", help="Browse starred emails")
    p_starred.add_argument("page", nargs="?", type=int, default=1, help="Page number")

    # suggest
    p_suggest = sub.add_parser("suggest", help="Get document suggestions")
    p_suggest.add_argument("query", help="Search query")

    # popular
    sub.add_parser("popular", help="Show popular searches")

    # stats
    sub.add_parser("stats", help="Show archive statistics")

    # person
    p_person = sub.add_parser("person", help="Search for a person")
    p_person.add_argument("name", help="Person name")

    args = parser.parse_args()

    if args.command is None:
        interactive()
    elif args.command == "search":
        cmd_search(args.query, limit=args.limit, page=args.page, source=args.source,
                   after=args.after, before=args.before)
    elif args.command == "read":
        cmd_read(args.doc_id)
    elif args.command == "inbox":
        cmd_inbox(args.page)
    elif args.command in ("sent", "starred"):
        cmd_inbox(args.page, source=args.command)
    elif args.command == "suggest":
        cmd_suggest(args.query)
    elif args.command == "popular":
        cmd_popular()
    elif args.command == "stats":
        cmd_stats()
    elif args.command == "person":
        cmd_person(args.name)


if __name__ == "__main__":
    main()
