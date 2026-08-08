#!/usr/bin/env python3
"""
verify_claims.py

A helper script for the deep-research-hitl skill.
Audits research markdown artifacts for claim grounding, link validity,
and evidence coverage.
"""

import sys
import os
import re
import json

def audit_research_artifact(filepath):
    if not os.path.exists(filepath):
        print(f"[ERROR] Artifact file not found: {filepath}")
        sys.exit(1)

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extract claims tables or marked claims
    claim_pattern = re.compile(r'\|\s*(C-\d+|Claim\s*\d+)\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|')
    matches = claim_pattern.findall(content)

    print(f"=== Research Artifact Claims Audit: {os.path.basename(filepath)} ===")
    print(f"Total structured claims detected: {len(matches)}\n")

    verified_count = 0
    unverified_count = 0

    for m in matches:
        claim_id, summary, source, status, confidence = [x.strip() for x in m]
        print(f"[{claim_id}] {summary[:60]}...")
        print(f"  ├─ Source/Ref: {source}")
        print(f"  ├─ Status: {status}")
        print(f"  └─ Confidence: {confidence}")

        # Basic verification heuristic
        if "verified" in status.lower() or "confirmed" in status.lower() or "verified" in confidence.lower():
            verified_count += 1
        else:
            unverified_count += 1
        print()

    # Check for file:// links in the artifact
    file_links = re.findall(r'\[([^\]]+)\]\((file:///[^\)]+)\)', content)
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
    print(f"Verified Claims: {verified_count}")
    print(f"Unverified/Pending Claims: {unverified_count}")
    score = (verified_count / len(matches) * 100) if matches else 100.0
    print(f"Evidence Grounding Score: {score:.1f}%")

    if score < 80.0:
        print("\n[ACTION REQUIRED] Grounding score is below 80%. Gather more evidence or adjust claim confidence before HITL submission.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 verify_claims.py <path_to_research_artifact.md>")
        sys.exit(1)
    audit_research_artifact(sys.argv[1])
