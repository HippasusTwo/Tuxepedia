# Tuxepedia full history

A complete copy of the public history of the old wiki at wiki.tuxemon.org,
kept for safety and for CC BY-SA attribution. Made with
`tools/archive_history.py` on 2026-12-16. `archive/wikitext/` has only the
current text of each page. This folder has every revision.

| | |
|---|---|
| Pages (all namespaces) | 7,679 (190 redirects) |
| Revisions | 34,158, from 2016-02-04 to 2026-10-22 |
| Named editors / IP editors | 146 / 38 |
| Uploaded files / file versions | 5,387 / 6,697 (1,310 superseded versions) |
| Log entries | 22,312 |
| Registered accounts | 1,591 |

## What's here (in git)

- `tuxepedia-history.xml.xz`: every revision of every page as a MediaWiki
  XML dump (export-0.11), with author, timestamp, edit summary and full text.
  You can load it into a fresh MediaWiki with `importDump.php`. You can also
  open it with any XML or dump tool, e.g. `xz -dc tuxepedia-history.xml.xz | less`.
- `revisions.jsonl.xz`: the same revisions, one JSON object per line, oldest
  first. It also has the change tags the XML leaves out.
- `pages.json.xz`: every page with its id, namespace, redirect target and
  latest revision.
- `files.json.xz`: every version of every upload, with uploader, timestamp,
  upload comment, size, sha1, original URL, and the path under `files/` where
  its bytes were saved.
- `logs.jsonl.xz`: every public log entry: uploads, overwrites, moves,
  deletions, imports, blocks, rights changes, new accounts and so on.
- `users.json.xz`: every account with its edit count, groups and registration date.
- `siteinfo.json`: the wiki's configuration, namespaces, extensions and statistics.

## Not in git

- `files/<File name>/<timestamp>_<sha1>.<ext>`: the bytes of every file
  version, old ones included (about 330 MB). Keep a copy somewhere safe, such
  as a release asset or cloud storage. To rebuild it, run
  `python tools/archive_history.py --only files` while the wiki is up.
- The uncompressed `*.json` / `*.jsonl` files that the script works from.

## Gaps

- **Deleted pages and files.** The wiki reports 37,111 edits, but the public
  API only returns the 34,158 on pages that still exist. The other ~2,950 sit
  on the 1,410 pages and files deleted over the years, which were mostly spam.
  The deletion log in `logs.jsonl.xz` records what was deleted, by whom and
  why, but not the content. Getting that content needs an admin account
  (`deletedhistory` right) or a database dump.
- **Two file versions whose bytes don't match the wiki's records.**
  `files.json` marks them with `sha1_mismatch`:
  - `File:Foofle-front.png` @ 2016-07-29T04:59:43Z. The wiki serves the
    2026-05-10 version's bytes for this one.
  - `File:Poisoned-small.png` @ 2023-05-08T12:23:02Z. The wiki serves
    182 bytes where it records 199.

  The originals of these two are gone from the server.
