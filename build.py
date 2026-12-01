#!/usr/bin/env python3
"""
Generate the mighty-pen marketplace from the LIVE skills in
~/.claude/skills/. Re-run this after editing any skill, then commit + push.

    python3 build.py [version]      # default version 1.0.0

Why this exists: installed plugins live in a cache dir, not ~/.claude/skills/,
and cannot reach files outside their own plugin root. So every cross-skill path
inside a SKILL.md must be rewritten to the ${CLAUDE_PLUGIN_ROOT} form. This
script copies the skills into the plugin layout and does that rewrite, so the
live skills stay the single source of truth.

The plugin marketplace is the ONLY distribution channel. The claude.ai
Shared Skills library was retired Jul 6 2026 (uploads there went stale
between deploys and duplicate copies hijacked skill triggers in desktop
sessions). Do not re-add an upload step.
"""
import os, sys, shutil, json

HOME = os.path.expanduser("~")
SRC  = os.path.join(HOME, ".claude", "skills")
REPO = os.path.dirname(os.path.abspath(__file__))
VERSION = sys.argv[1] if len(sys.argv) > 1 else "1.0.0"

KIT = ["craft", "tone-and-guidelines", "voice-profiles",
       "no-slops", "content-formats",
       "ogilvy-copywriting", "blog", "search-weave",
       "headline-lab", "socialize"]
STANDALONE = ["red-pen"]
RESEARCH = ["cited-works"]
INSIGHTS = ["seo-geo", "aeo-insights"]
STRAT = ["content-strat"]

# Reference files content-strat shares with craft. Installed plugins can't read
# across plugin roots, so build copies craft's versions into content-strat on
# every run (craft stays the single source of truth) and repoints any craft
# path inside them.
SHARED_REFS = ["schwartz-copywriting.md", "schwartz-5x5-matrix.md",
               "jtbd-four-forces.md", "voc-message-mining.md"]

EXCLUDE_NAMES  = {".last-source-check", ".DS_Store", "__pycache__", ".git"}
EXCLUDE_SUFFIX = (".pyc",)

def ignore(_dir, names):
    return [n for n in names if n in EXCLUDE_NAMES or n.endswith(EXCLUDE_SUFFIX)]

def rewrite_md(text, self_name, sibling_names):
    # D: craft's monthly-check tracker -> a writable, persistent spot
    #    (the plugin cache is volatile and changes on every update)
    text = text.replace("~/.claude/skills/craft/.last-source-check",
                        "~/.claude/.craft-last-source-check")
    # A: absolute sibling/own refs -> plugin root (leaves ~/.config/claude-seo alone)
    text = text.replace("~/.claude/skills/", "${CLAUDE_PLUGIN_ROOT}/skills/")
    # C: short-form sibling refs  `<skill>/...  ->  `${CLAUDE_PLUGIN_ROOT}/skills/<skill>/...
    for name in sibling_names:
        text = text.replace("`" + name + "/",
                            "`${CLAUDE_PLUGIN_ROOT}/skills/" + name + "/")
    # B: bare own refs  `references/... and `scripts/...  ->  plugin-root self paths
    text = text.replace("`references/",
                        "`${CLAUDE_PLUGIN_ROOT}/skills/" + self_name + "/references/")
    text = text.replace("`scripts/",
                        "`${CLAUDE_PLUGIN_ROOT}/skills/" + self_name + "/scripts/")
    return text

def copy_skill(src_skill_dir, dest_skills_dir, self_name, sibling_names):
    dst = os.path.join(dest_skills_dir, self_name)
    shutil.copytree(src_skill_dir, dst, ignore=ignore)
    for root, _dirs, files in os.walk(dst):
        for f in files:
            if f.endswith(".md"):
                p = os.path.join(root, f)
                with open(p, encoding="utf-8") as fh:
                    t = fh.read()
                t2 = rewrite_md(t, self_name, sibling_names)
                if t2 != t:
                    with open(p, "w", encoding="utf-8") as fh:
                        fh.write(t2)

def build_plugin(plugin_name, skill_list, description):
    pdir = os.path.join(REPO, "plugins", plugin_name)
    if os.path.exists(pdir):
        shutil.rmtree(pdir)
    os.makedirs(os.path.join(pdir, ".claude-plugin"))
    skills_dir = os.path.join(pdir, "skills")
    os.makedirs(skills_dir)
    for s in skill_list:
        copy_skill(os.path.join(SRC, s), skills_dir, s, skill_list)
    plugin_json = {
        "name": plugin_name,
        "description": description,
        "version": VERSION,
        "author": {"name": "Taylor"},
    }
    with open(os.path.join(pdir, ".claude-plugin", "plugin.json"), "w") as fh:
        json.dump(plugin_json, fh, indent=2)
        fh.write("\n")
    print("  built plugin %-18s (%d skills)" % (plugin_name, len(skill_list)))

def sync_shared_refs():
    src = os.path.join(REPO, "plugins", "fresh-ink", "skills", "craft", "references")
    dst = os.path.join(REPO, "plugins", "content-strat", "skills", "content-strat", "references")
    os.makedirs(dst, exist_ok=True)
    for name in SHARED_REFS:
        with open(os.path.join(src, name), encoding="utf-8") as fh:
            t = fh.read()
        t = t.replace("/skills/craft/references/", "/skills/content-strat/references/")
        with open(os.path.join(dst, name), "w", encoding="utf-8") as fh:
            fh.write(t)
    print("  synced %d shared refs craft -> content-strat" % len(SHARED_REFS))

def main():
    build_plugin("fresh-ink", KIT,
        "The make-it kit: routing spine, three voice registers (personal, professional, "
        "B2B tech buyer), voice capture, content and career formats, headline lab, "
        "per-platform social writing, Ogilvy, slop audit, and search-weave, the SEO and "
        "AEO structural pass.")
    build_plugin("red-pen", STANDALONE,
        "The fix-it tool: a tough, exacting copyeditor with verdict-first review, "
        "quick-fix or full report, developmental and proofread-only modes, and "
        "concreteness scoring.")
    build_plugin("cited-works", RESEARCH,
        "The find-it tool: a research assistant with newsroom-strict sourcing. Traces "
        "every stat to its primary source, dates it, checks it against a do-not-cite "
        "trap list, delivers a ready-to-use citation, and fact-checks finished drafts "
        "claim by claim.")
    build_plugin("insights", INSIGHTS,
        "The measure-it tool: live GA4 and Search Console numbers, the SEO tool map, and "
        "AI-answer visibility (named vs cited, term winnability, before-and-after). Dormant "
        "until wired: without a connection it says so and stays out of the way.")
    build_plugin("content-strat", STRAT,
        "The plan-it tool: a B2B content strategist. ICP and buying committee, "
        "positioning and point of view, pillars, ideation, editorial planning, "
        "content audits, distribution, and measurement tied to pipeline.")
    sync_shared_refs()
    marketplace = {
        "name": "mighty-pen",
        "owner": {"name": "Taylor"},
        "description": "Personal writing and editing skills: plan, research, draft, and edit.",
        "plugins": [
            {"name": "fresh-ink", "source": "./plugins/fresh-ink",
             "description": "The make-it kit: routing spine + craft + three voice registers + formats + headlines + social + SEO/AEO structure.",
             "version": VERSION},
            {"name": "red-pen", "source": "./plugins/red-pen",
             "description": "The fix-it tool: verdict-first copyedit, developmental and proofread modes, concreteness scoring.",
             "version": VERSION},
            {"name": "cited-works", "source": "./plugins/cited-works",
             "description": "The find-it tool: newsroom-strict sourcing, trap-list checks, ready-to-use citations, draft fact-checks.",
             "version": VERSION},
            {"name": "insights", "source": "./plugins/insights",
             "description": "The measure-it tool: GA4, Search Console, and AI-answer visibility. Dormant until wired.",
             "version": VERSION},
            {"name": "content-strat", "source": "./plugins/content-strat",
             "description": "The plan-it tool: B2B content strategy, ideation, editorial plans, audits, distribution, measurement.",
             "version": VERSION},
        ],
    }
    os.makedirs(os.path.join(REPO, ".claude-plugin"), exist_ok=True)
    with open(os.path.join(REPO, ".claude-plugin", "marketplace.json"), "w") as fh:
        json.dump(marketplace, fh, indent=2)
        fh.write("\n")
    print("marketplace built at version %s" % VERSION)

if __name__ == "__main__":
    main()
