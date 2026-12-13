"""Check every link in the proof map (index.html) without opening a browser.

Usage, from the repository root:
    python3 research/visualization/check_links.py            # local files and anchors
    python3 research/visualization/check_links.py --online   # also request each external URL once

What it checks:
- every relative link target ('../...') exists, resolved from research/visualization/;
- every node's `section` anchor, and every `MD + '#...'` or `LIT + '#...'` link, names a
  heading of the Markdown file it points into. Anchors follow GitHub's heading slugs, so a
  bold paragraph title (**...**) has no anchor and fails here;
- links into research/extra_info/ are listed separately. That folder is git-ignored, so those
  links work only on a machine that has it; a missing one is a warning, not a failure;
- with --online, each external URL is requested once and its HTTP status is printed.

Opened from disk, a Markdown link shows the raw file from the top: the anchor scrolls only
where the file is rendered (GitHub). The anchor check still keeps those links correct there.

Exit status 1 if a local target or an anchor is missing, or an external URL fails.
"""
import os
import re
import sys
import unicodedata
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, 'index.html')
LOCAL_ONLY = os.path.normpath(os.path.join(HERE, '..', 'extra_info'))


def slugify(heading):
    """GitHub heading slug: lower case, drop punctuation and symbols, spaces to hyphens."""
    t = heading.strip().lower()
    t = re.sub(r'`([^`]*)`', r'\1', t)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = t.replace('*', '')
    keep = (ch for ch in t if ch in ' -_' or unicodedata.category(ch)[0] in 'LN' or unicodedata.category(ch) == 'Mn')
    return ''.join(keep).replace(' ', '-')


def heading_slugs(md_path):
    slugs, seen, in_code = set(), {}, False
    with open(md_path, encoding='utf-8') as fh:
        for line in fh:
            if line.startswith('```'):
                in_code = not in_code
                continue
            m = None if in_code else re.match(r'^(#{1,6})\s+(.*?)\s*#*\s*$', line)
            if m:
                s = slugify(m.group(2))
                n = seen.get(s, 0)
                seen[s] = n + 1
                slugs.add(s if n == 0 else f'{s}-{n}')
    return slugs


def main():
    online = '--online' in sys.argv[1:]
    src = open(PAGE, encoding='utf-8').read()
    consts = dict(re.findall(r"^const ([A-Z_]+) = '(\.\./[^']+)';", src, re.M))

    # (link as written, path relative to this folder, anchor or None)
    links = []
    for raw in re.findall(r"'(\.\./[^']*)'", src) + re.findall(r'href="(\.\./[^"]+)"', src):
        path, _, frag = raw.partition('#')
        links.append((raw, path, frag or None))
    for name, frag in re.findall(r"\b([A-Z_]+) \+ '#([^']+)'", src):
        if name in consts:
            links.append((f'{name} + #{frag}', consts[name], frag))
    md = consts.get('MD', '../erdos_straus.md')
    for node, sec in re.findall(r"\n  \{ id: '([^']+)'.*?section: '([^']*)'", src, re.S):
        links.append((f'section of node {node}', md, sec))

    failures, local_only, slug_cache = [], [], {}
    for shown, path, frag in sorted(set(links)):
        target = os.path.normpath(os.path.join(HERE, path))
        is_local_only = target.startswith(LOCAL_ONLY)
        if is_local_only:
            local_only.append(shown)
        if not os.path.exists(target):
            (local_only if is_local_only else failures).append(f'{shown}: file not found ({path})')
            continue
        if frag and target.endswith('.md'):
            if target not in slug_cache:
                slug_cache[target] = heading_slugs(target)
            if frag not in slug_cache[target]:
                failures.append(f'{shown}: no heading with anchor #{frag} in {path}')

    external = sorted(set(re.findall(r"'(https?://[^']+)'", src)))
    print(f'{len(set(links))} local links and anchors checked; {len(external)} external URLs')
    if local_only:
        print('Local only (research/extra_info/ is git-ignored):')
        for s in sorted(set(local_only)):
            print('  ', s)
    if online:
        for url in external:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (link check)'})
            try:
                with urllib.request.urlopen(req, timeout=25) as resp:
                    status = resp.status
            except Exception as exc:  # report every failure kind the same way
                status = getattr(exc, 'code', None) or type(exc).__name__
            print(f'  {status}  {url}')
            if status != 200:
                failures.append(f'{url}: {status}')
    if failures:
        print('FAILED:')
        for f in failures:
            print('  ', f)
        sys.exit(1)
    print('All links resolve.')


if __name__ == '__main__':
    main()
