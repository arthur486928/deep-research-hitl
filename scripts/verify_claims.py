#!/usr/bin/env python3
"""
verify_claims.py

A helper script for the deep-research-hitl skill.

Normal usage (single artifact):
    python3 verify_claims.py <path_to_research_artifact.md>

Audits a research markdown artifact for claim grounding, link validity, and
coverage. Output is diagnostic: low scores signal opportunities to firm up
claims, NOT an automatic pass/fail verdict.

Diff usage (compare two research_notes.md snapshots across cycles):
    python3 verify_claims.py --diff <older>.md <newer>.md

Reports the marginal change in claims and evidence between two cycles. If the
marginal delta is ~0 (no new claims, no confidence lift), the branch has likely
saturated - a signal the agent can offer to the human, not a hard cap.
"""

import sys
import os
import re

CLAIM_PATTERN = re.compile(
    r'\|\s*(C-\d+|Claim\s*\d+)\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|'
)
FILE_LINK_PATTERN = re.compile(r'\[([^\]]+)\]\((file:///[^\)]+)\)')


def parse_claims(content):
    """Return a dict of claim_id -> (summary, source, status, confidence)."""
    claims = {}
    for m in CLAIM_PATTERN.findall(content):
        claim_id, summary, source, status, confidence = [x.strip() for x in m]
        claims[claim_id] = (summary, source, status, confidence)
    return claims


def verified_count(claims, content):
    verified = 0
    for (summary, source, status, confidence) in claims.values():
        st = status.lower().strip()
        # Only exact verified/confirmed count. Beware "Unverified" containing
        # the substring "verified" - it must NOT count.
        if st in ('verified', 'confirmed'):
            verified += 1
    return verified


def _conf(conf_str):
    """Best-effort extraction of a numeric confidence (1-5) from a cell string."""
    m = re.search(r'(\d+)', conf_str)
    return int(m.group(1)) if m else 0


def audit_research_artifact(filepath):
    if not os.path.exists(filepath):
        print(f"[ERROR] Artifact file not found: {filepath}")
        sys.exit(1)

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    claims = parse_claims(content)
    print(f"=== Research Artifact Claims Audit: {os.path.basename(filepath)} ===")
    print(f"Total structured claims detected: {len(claims)}\n")

    verified = verified_count(claims, content)
    unverified = len(claims) - verified

    for claim_id, (summary, source, status, confidence) in claims.items():
        print(f"[{claim_id}] {summary[:60]}...")
        print(f"  |- Source/Ref: {source}")
        print(f"  |- Status: {status}")
        print(f"  '- Confidence: {confidence}")
        print()

    # Check for file:// links in the artifact
    file_links = FILE_LINK_PATTERN.findall(content)
    missing_files = []
    for link_text, link_url in file_links:
        path = link_url.replace("file://", "").split("#")[0]
        if not os.path.exists(path):
            missing_files.append(path)

    print("=== File Link Verification ===")
    print(f"Total file links: {len(file_links)}")
    if missing_files:
        print(f"[WARNING] Broken file links found ({len(missing_files)}):")
        for mf in missing_files:
            print(f"  - {mf}")
    else:
        print("[OK] All referenced local files exist.")

    print("\n=== Audit Summary ===")
    print(f"Verified Claims: {verified}")
    print(f"Unverified/Pending Claims: {unverified}")
    score = (verified / len(claims) * 100) if claims else 100.0
    print(f"Evidence Grounding Score: {score:.1f}%")
    if score < 80.0:
        print("\n[DIAGNOSTIC] Grounding is below 80%. Surface these as options at"
              " the next checkpoint to firm up, widen, or proceed - it is not an"
              " automatic re-entry gate.")


def diff_artifacts(old_path, new_path):
    def read(p):
        with open(p, 'r', encoding='utf-8') as f:
            return f.read()

    for p in (old_path, new_path):
        if not os.path.exists(p):
            print(f"[ERROR] Artifact file not found: {p}")
            sys.exit(1)

    old_content = read(old_path)
    new_content = read(new_path)
    old_claims = parse_claims(old_content)
    new_claims = parse_claims(new_content)

    added_ids = [cid for cid in new_claims if cid not in old_claims]
    removed_ids = [cid for cid in old_claims if cid not in new_claims]
    confidence_lifted = []
    for cid in old_claims:
        if cid in new_claims and _conf(new_claims[cid][3]) > _conf(old_claims[cid][3]):
            confidence_lifted.append(cid)

    old_verified = verified_count(old_claims, old_content)
    new_verified = verified_count(new_claims, new_content)

    print("=== Cycle-to-Cycle Marginal Change (Saturation Signal) ===")
    print(f"Old: {os.path.basename(old_path)}  |  New: {os.path.basename(new_path)}")
    print(f"Claims: {len(old_claims)} -> {len(new_claims)} "
          f"(+{len(added_ids)}, -{len(removed_ids)})")
    print(f"Verified: {old_verified} -> {new_verified} "
          f"(change {new_verified - old_verified:+d})")
    print(f"Confidence lifted: {len(confidence_lifted)}")

    score_old = (old_verified / len(old_claims) * 100) if old_claims else 100.0
    score_new = (new_verified / len(new_claims) * 100) if new_claims else 100.0
    delta = score_new - score_old
    print(f"Evidence Grounding Score: {score_old:.1f}% -> {score_new:.1f}% "
          f"(delta {delta:+.1f} points)")

    print("\n--- Added Claims ---")
    for cid in added_ids:
        print(f"  + {cid}: {new_claims[cid][0][:60]}")
    print("--- Confidence Lifted ---")
    for cid in confidence_lifted:
        print(f"  * {cid}: {old_claims[cid][3]} -> {new_claims[cid][3]}")

    additive = len(added_ids) + len(confidence_lifted)
    if additive == 0:
        print("\n[SATURATION SIGNAL] No new claims and no confidence lift this"
              " cycle. This branch may be exhausted - offer it to the human,"
              " but do not treat it as a hard stop.")
    elif additive <= 2:
        print("\n[MILD] Small marginal gain - likely approaching saturation.")
    else:
        print("\n[ACTIVE] Meaningful marginal gain - keep supporting this branch"
              " while it stays productive.")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--diff"]
    if "--diff" in sys.argv[1:]:
        if len(args) < 2:
            print("Usage: python3 verify_claims.py --diff <older.md> <newer.md>")
            sys.exit(1)
        diff_artifacts(args[0], args[1])
    else:
        if len(args) < 1:
            print("Usage: python3 verify_claims.py <path_to_research_artifact.md>")
            sys.exit(1)
        audit_research_artifact(args[0])

