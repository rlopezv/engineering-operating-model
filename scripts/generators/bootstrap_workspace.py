#!/usr/bin/env python3
"""
bootstrap_workspace.py
"""

from __future__ import annotations
import argparse
import sys
from pathlib import Path
from textwrap import dedent

WHITEPAPER_FILES = {
    "whitepaper/sections/01-executive-summary.md": """
# Executive Summary

## Purpose
Summarize the engineering problem, the proposed operating model, and the expected organizational value.
""",
    "whitepaper/sections/02-engineering-challenge.md": """
# The Engineering Challenge

## Purpose
Explain the structural problems faced by modern engineering organizations.
""",
    "whitepaper/sections/03-engineering-operating-model.md": """
# Engineering Operating Model

## Purpose
Define the core lifecycle and the overall system of engineering.
""",
    "whitepaper/sections/04-engineering-domains.md": """
# Engineering Domains

## Purpose
Describe the stable domains of responsibility in the model.
""",
    "whitepaper/sections/05-engineering-capabilities.md": """
# Engineering Capabilities

## Purpose
Explain how technologies are incorporated as capabilities without changing the core domains.
""",
    "whitepaper/sections/06-engineering-governance-model.md": """
# Engineering Governance Model

## Purpose
Explain how the engineering system is governed at scale.
""",
    "whitepaper/sections/07-engineering-knowledge-system.md": """
# Engineering Knowledge System

## Purpose
Describe how reusable engineering knowledge is stored, curated, and applied.
""",
    "whitepaper/sections/08-multi-repository-architecture.md": """
# Multi-Repository Architecture

## Purpose
Explain how engineering artifacts are distributed across repository layers.
""",
    "whitepaper/sections/09-solution-architecture-model.md": """
# Solution Architecture Model

## Purpose
Show how a concrete solution is instantiated from the operating model.
""",
    "whitepaper/sections/10-organizational-multi-solution-architecture.md": """
# Organizational Multi-Solution Architecture

## Purpose
Explain how the model supports multiple concurrent solutions.
""",
    "whitepaper/sections/11-service-catalog.md": """
# Service Catalog

## Purpose
Explain how the system becomes discoverable and governable at scale.
""",
    "whitepaper/sections/12-governance-automation.md": """
# Governance Automation

## Purpose
Describe how governance is enforced through automation.
""",
    "whitepaper/sections/13-economic-and-infrastructure-considerations.md": """
# Economic and Infrastructure Considerations

## Purpose
Provide a realistic view of infrastructure needs, operating costs, and trade-offs.
""",
    "whitepaper/sections/14-implementation-strategy.md": """
# Implementation Strategy

## Purpose
Explain how to adopt the model incrementally.
""",
    "whitepaper/sections/15-benefits-and-trade-offs.md": """
# Benefits and Trade-offs

## Purpose
Provide a balanced assessment of the model.
""",
    "whitepaper/sections/16-conclusion.md": """
# Conclusion

## Purpose
Close the whitepaper by reinforcing the main argument.
""",
    "whitepaper/diagrams/diagram-index.md": """
# Diagram Index

1. Engineering Lifecycle
2. Engineering Domains
3. Engineering Capability Map
4. Engineering Governance Stack
5. Engineering Knowledge System
6. Multi-Repository Architecture
7. Solution Template
8. Service Catalog Architecture
""",
}

IMPLEMENTATION_FILES = {
    "implementation/framework-repo/01-scope.md": """
# Framework Repository Scope

## Purpose
Define what belongs in the framework repository and what does not.
""",
    "implementation/framework-repo/02-structure.md": """
# Framework Repository Structure

## Notes
This repository acts as the source model for downstream organizational instances.
""",
    "implementation/repository-blueprints/product-repo.md": """
# Product Repository Blueprint
""",
    "implementation/repository-blueprints/architecture-repo.md": """
# Architecture Repository Blueprint
""",
    "implementation/repository-blueprints/service-repo.md": """
# Service Repository Blueprint
""",
    "implementation/repository-blueprints/data-repo.md": """
# Data Repository Blueprint
""",
    "implementation/repository-blueprints/infra-repo.md": """
# Infrastructure Repository Blueprint
""",
    "implementation/repository-blueprints/operations-repo.md": """
# Operations Repository Blueprint
""",
    "implementation/organizational-multi-repo/01-target-structure.md": """
# Organizational Multi-Repo Target Structure
""",
    "implementation/solution-templates/01-solution-template.md": """
# Solution Template
""",
    "implementation/service-catalog/01-catalog-model.md": """
# Service Catalog Model
""",
    "implementation/platform/01-platform-scope.md": """
# Platform Scope
""",
}

SUPPORT_FILES = {
    "whitepaper/notes/backlog.md": "# Whitepaper Backlog\n",
    "implementation/notes/backlog.md": "# Implementation Backlog\n",
}

def resolve_repo_root() -> Path:
    cwd = Path.cwd().resolve()
    if (cwd / "checkpoints").exists() and (cwd / "whitepaper").exists():
        return cwd
    for parent in [cwd, *cwd.parents]:
        if (parent / "checkpoints").exists() and (parent / "whitepaper").exists():
            return parent
    raise FileNotFoundError("Could not locate repository root.")

def normalize(content: str) -> str:
    return dedent(content).strip() + "\n"

def create_file(path: Path, content: str, force: bool, dry_run: bool):
    if path.exists() and not force:
        return f"SKIP  {path} (already exists)"
    if dry_run:
        return f"WRITE {path}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(normalize(content), encoding="utf-8")
    return f"WRITE {path}"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    try:
        repo_root = resolve_repo_root()
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    all_files = {}
    all_files.update(WHITEPAPER_FILES)
    all_files.update(IMPLEMENTATION_FILES)
    all_files.update(SUPPORT_FILES)

    for relative_path, content in all_files.items():
        msg = create_file(repo_root / relative_path, content, args.force, args.dry_run)
        print(msg)

    if not args.dry_run:
        print('\nSuggested next commit:')
        print('git add . && git commit -m "Bootstrap whitepaper and implementation skeleton"')
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
