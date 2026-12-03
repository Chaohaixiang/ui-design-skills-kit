#!/usr/bin/env python3
"""Rank VoltAgent awesome-design-md DESIGN.md files for a prototype brief."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


DOMAIN_HINTS = {
    "saas": ["linear.app", "stripe", "vercel", "airtable", "notion", "resend", "posthog", "intercom"],
    "dashboard": ["linear.app", "airtable", "stripe", "posthog", "clickhouse", "mongodb", "supabase"],
    "admin": ["linear.app", "airtable", "notion", "stripe", "intercom"],
    "ai": ["cursor", "claude", "mistral.ai", "cohere", "together.ai", "replicate", "ollama", "minimax"],
    "devtool": ["cursor", "warp", "raycast", "vercel", "supabase", "github", "opencode.ai"],
    "developer": ["cursor", "warp", "raycast", "vercel", "supabase", "opencode.ai", "clickhouse"],
    "fintech": ["stripe", "coinbase", "revolut", "wise", "mastercard", "binance", "kraken"],
    "crypto": ["coinbase", "binance", "kraken"],
    "trading": ["coinbase", "binance", "kraken"],
    "commerce": ["shopify", "nike", "airbnb", "pinterest", "starbucks"],
    "ecommerce": ["shopify", "nike", "pinterest", "starbucks"],
    "marketplace": ["airbnb", "shopify", "pinterest", "uber"],
    "consumer": ["airbnb", "spotify", "nike", "pinterest", "starbucks", "apple"],
    "luxury": ["bugatti", "ferrari", "lamborghini", "bmw-m", "tesla", "apple"],
    "automotive": ["bmw", "bmw-m", "bugatti", "ferrari", "lamborghini", "tesla", "renault"],
    "editorial": ["wired", "theverge", "apple", "nvidia"],
    "media": ["wired", "theverge", "spotify", "pinterest"],
    "docs": ["mintlify", "notion", "vercel", "supabase", "mongodb"],
    "collaboration": ["figma", "miro", "slack", "notion", "airtable"],
    "creative": ["figma", "framer", "webflow", "runwayml", "miro", "raycast"],
    "playful": ["figma", "miro", "lovable", "nintendo-2001", "spotify"],
    "premium": ["apple", "bugatti", "ferrari", "bmw", "bmw-m", "stripe"],
    "minimal": ["apple", "linear.app", "vercel", "cal", "resend", "superhuman"],
    "technical": ["cursor", "clickhouse", "hashicorp", "mongodb", "supabase", "nvidia"],
    "enterprise": ["ibm", "hashicorp", "slack", "intercom", "mongodb", "stripe"],
    "retro": ["dell-1996", "nintendo-2001"],
}


TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9.+-]*")


def tokens(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def design_dirs(repo: Path) -> list[Path]:
    root = repo / "design-md"
    if not root.exists():
        raise SystemExit(f"design-md directory not found: {root}")
    return sorted([p for p in root.iterdir() if p.is_dir() and (p / "DESIGN.md").exists()])


def summarize(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="ignore")
    headings = []
    for line in text.splitlines():
        if line.startswith("#"):
            headings.append(line.strip("# ").strip())
        if len(headings) >= 8:
            break
    overview = ""
    match = re.search(r"## Overview\s+(.+?)(?:\n## |\Z)", text, re.S | re.I)
    if match:
        overview = " ".join(match.group(1).split())[:260]
    return " | ".join([h for h in headings if h]) + (f" :: {overview}" if overview else "")


def score_design(name: str, summary: str, query_terms: list[str]) -> tuple[int, list[str]]:
    haystack = " ".join([name.replace("-", " "), name.replace(".", " "), summary.lower()])
    score = 0
    reasons: list[str] = []

    for term in query_terms:
        if term in haystack:
            score += 3
            if len(reasons) < 4:
                reasons.append(f"matches '{term}'")

    for term in query_terms:
        for hint, names in DOMAIN_HINTS.items():
            if term == hint and name in names:
                score += 12
                reasons.append(f"strong {hint} fit")
            elif term in hint and name in names:
                score += 5
                reasons.append(f"related to {hint}")

    if name in query_terms:
        score += 20
        reasons.append("explicitly named")

    return score, reasons[:5]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, help="Path to VoltAgent/awesome-design-md")
    parser.add_argument("--query", required=True, help="Prototype brief or keywords")
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args()

    repo = Path(args.repo)
    query_terms = tokens(args.query)
    rows = []

    for folder in design_dirs(repo):
        name = folder.name
        design = folder / "DESIGN.md"
        summary = summarize(design)
        score, reasons = score_design(name, summary, query_terms)
        if score > 0:
            rows.append(
                {
                    "name": name,
                    "score": score,
                    "path": str(design),
                    "reasons": reasons or ["general visual reference"],
                    "summary": summary,
                }
            )

    if not rows:
        for fallback in ["linear.app", "stripe", "apple", "figma", "vercel", "notion", "cursor", "airbnb"]:
            folder = repo / "design-md" / fallback
            design = folder / "DESIGN.md"
            if design.exists():
                rows.append(
                    {
                        "name": fallback,
                        "score": 1,
                        "path": str(design),
                        "reasons": ["broad default reference"],
                        "summary": summarize(design),
                    }
                )

    rows = sorted(rows, key=lambda row: (-row["score"], row["name"]))[: args.limit]

    if args.format == "json":
        print(json.dumps(rows, indent=2, ensure_ascii=False))
    else:
        for index, row in enumerate(rows, 1):
            print(f"{index}. {row['name']} (score {row['score']})")
            print(f"   path: {row['path']}")
            print(f"   why: {', '.join(row['reasons'])}")
            if row["summary"]:
                print(f"   signals: {row['summary'][:360]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
