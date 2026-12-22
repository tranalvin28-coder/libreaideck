#!/usr/bin/env python3
"""Fail the build if public/_redirects would break the Cloudflare deploy.

Cloudflare counts every rule after the first dynamic one (with :placeholder or *) toward the 100 dynamic-rule limit,
and allows 2,000 static rules. Keep static rules first and dynamic rules in one block at the end.
"""
import pathlib, re, sys

rules = [l.split()[0] for l in pathlib.Path("public/_redirects").read_text().splitlines() if l.strip() and not l.lstrip().startswith("#")]
dyn = [i for i, s in enumerate(rules) if "*" in s or re.search(r":[A-Za-z]", s)]
counted = len(rules) - dyn[0] if dyn else 0
static = len(rules) - counted
print(f"[REDIRECTS] {len(rules)} rules: {static} static, {counted} counted as dynamic (limits 2000 / 100)")
if counted > 100 or static > 2000 or len(set(rules)) != len(rules):
    sys.exit("[REDIRECTS] Over the Cloudflare limit or duplicate sources. Move static rules above the dynamic block.")
