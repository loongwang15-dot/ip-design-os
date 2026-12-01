#!/usr/bin/env python3
"""SEH skill pipeline — 对目标技能目录执行 SEH 全流程：清单→校验→打包→注册→运行时→图谱→部署。

用法:
    python seh_pipeline.py --target <技能目录>
    python seh_pipeline.py --target <技能目录> --fix      # 自动补齐缺失的 SEH 必需文件
    python seh_pipeline.py --target <技能目录> --registry <自定义registry.json> --graph <自定义knowledge-graph.json>

说明:
    - 依赖已安装的 SEH（seh-engineering 仓库，11 个 seh_* 模块可 import）。
    - 自动通过 seh_core 模块位置定位仓库根，registry/graph 默认落在 <repo>/registry/ 下。
    - --fix 只新建缺失项，绝不修改已有文件。
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path


def ensure_seh() -> bool:
    try:
        import seh_core  # noqa: F401
        import seh_registry  # noqa: F401
        import seh_validator  # noqa: F401
        import seh_package  # noqa: F401
        return True
    except ImportError:
        return False


def seh_repo_root() -> Path:
    import seh_core
    # seh_core.__file__ -> <repo>/packages/seh-core/seh_core/__init__.py
    return Path(seh_core.__file__).resolve().parents[3]


def parse_frontmatter(root: Path):
    skill_md = root / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    name = re.search(r"^name:\s*(.+)$", text, re.M)
    desc = re.search(r"^description:\s*(.+)$", text, re.M)
    return (
        name.group(1).strip() if name else root.name,
        desc.group(1).strip() if desc else "",
    )


def to_slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def read_version(root: Path) -> str:
    v = root / "VERSION"
    if v.exists():
        return v.read_text(encoding="utf-8").strip()
    m = root / "manifest.yaml"
    if m.exists():
        mm = re.search(r"^version:\s*(\S+)", m.read_text(encoding="utf-8"), re.M)
        if mm:
            return mm.group(1)
    # 从 SKILL.md 提取版本声明（如 "# Version: v1.1" 或 frontmatter version:）
    skill_md = root / "SKILL.md"
    if skill_md.exists():
        text = skill_md.read_text(encoding="utf-8")
        for pat in (r"^#\s*Version[:\s]+v?([\d.]+)", r"^version:\s*[\"']?v?([\d.]+)"):
            mm = re.search(pat, text, re.M | re.I)
            if mm:
                return mm.group(1)
    return "0.1.0"


REQUIRED_FILES = {
    "SKILL.md", "manifest.yaml", "VERSION", "CHANGELOG.md", "README.md",
    "workflow", "knowledge", "examples", "tests",
}
FIX_FILES = {"VERSION", "manifest.yaml", "CHANGELOG.md", "README.md"}
FIX_DIRS = {"workflow", "knowledge", "examples", "tests"}


def fix_package(root: Path, skill_name: str, version: str) -> list[str]:
    created = []
    for d in FIX_DIRS:
        (root / d).mkdir(exist_ok=True)
        created.append(str(root / d))
    if not (root / "VERSION").exists():
        (root / "VERSION").write_text(version + "\n", encoding="utf-8")
        created.append(str(root / "VERSION"))
    if not (root / "manifest.yaml").exists():
        (root / "manifest.yaml").write_text(
            f"skill_id: skill.{to_slug(skill_name)}.v{version}\nname: {skill_name}\nversion: {version}\n",
            encoding="utf-8")
        created.append(str(root / "manifest.yaml"))
    if not (root / "CHANGELOG.md").exists():
        (root / "CHANGELOG.md").write_text(
            f"# Changelog\n\n## {version} ({date.today().isoformat()})\n- 由 seh-skill-manager 补齐包结构。\n",
            encoding="utf-8")
        created.append(str(root / "CHANGELOG.md"))
    if not (root / "README.md").exists():
        (root / "README.md").write_text(
            f"# {skill_name}\n\n版本 {version}。由 seh-skill-manager 补齐占位说明，请按技能实际功能补充 README。\n",
            encoding="utf-8")
        created.append(str(root / "README.md"))
    return created


def main() -> int:
    ap = argparse.ArgumentParser(description="SEH skill pipeline")
    ap.add_argument("--target", required=True, help="目标技能目录绝对路径")
    ap.add_argument("--registry", default=None, help="registry.json 路径（默认 <seh repo>/registry/registry.json）")
    ap.add_argument("--graph", default=None, help="knowledge-graph.json 路径（默认 <seh repo>/registry/knowledge-graph.json）")
    ap.add_argument("--fix", action="store_true", help="自动补齐缺失的 SEH 必需文件")
    args = ap.parse_args()

    root = Path(args.target).resolve()
    if not root.exists() or not (root / "SKILL.md").exists():
        print(f"[FAIL] 目标目录不存在或缺少 SKILL.md: {root}")
        return 1

    print("=" * 60)
    print("SEH skill pipeline")
    print(f"target: {root}")

    # 0) 环境检查
    if not ensure_seh():
        print("[FAIL] SEH 未安装：请先安装 seh-engineering（python -m pip 或 clone 后加入 site-packages .pth）。")
        return 1
    repo = seh_repo_root()
    print(f"seh repo: {repo}")

    from seh_core import SkillManifest
    from seh_validator import validate_manifest
    from seh_package import SkillPackage
    from seh_registry import Registry, RegistryRecord
    from seh_runtime import Runtime
    from seh_knowledge_graph import KnowledgeGraph, KnowledgeEntity, Relation

    # 1) 清单
    name, desc = parse_frontmatter(root)
    version = read_version(root)
    skill_id = f"skill.{to_slug(name)}.v{version}"
    manifest = SkillManifest(skill_id=skill_id, name=name, version=version,
                             category="", author="", status="registered",
                             compatibility={"description": desc[:60]})
    print(f"[1] manifest: {skill_id} | {name} v{version}")

    # 2) 校验
    try:
        validate_manifest(manifest.to_mapping())
        print("[2] validation: OK")
    except Exception as e:
        print(f"[2] validation FAIL: {e}")
        return 1

    # 3) 打包校验（可选 --fix 补齐）
    pkg = SkillPackage(root=root, manifest=manifest)
    issues = pkg.validate()
    if issues:
        print(f"[3] package issues: {issues}")
        if args.fix:
            created = fix_package(root, name, version)
            print(f"    --fix created: {len(created)} items")
            issues = SkillPackage(root=root, manifest=manifest).validate()
            print(f"    after fix: {issues if issues else 'OK'}")
        else:
            print("    提示: 可加 --fix 自动补齐缺失必需文件")
    else:
        print("[3] package: OK (9 项必需文件齐全)")

    # 4) 注册
    reg_path = Path(args.registry) if args.registry else (repo / "registry" / "registry.json")
    reg = Registry.load(reg_path)
    reg.register(RegistryRecord(
        skill_id=skill_id, name=name, version=version, status="registered",
        metadata={"install_date": date.today().isoformat(),
                  "root": str(root), "managed_by": "seh-skill-manager"}))
    reloaded = Registry.load(reg_path)
    rec = reloaded.get(skill_id)
    print(f"[4] registry: {rec.skill_id} {rec.version} {rec.status} -> {reg_path}")

    # 5) 运行时
    rt = Runtime("seh-runtime")
    rt.set(skill_id, {"status": "loaded", "state": "ready",
                      "loaded_at": date.today().isoformat()})
    print(f"[5] runtime: {rt.get(skill_id)}")

    # 6) 图谱登记（增量，不覆盖已有实体）
    graph_path = Path(args.graph) if args.graph else (repo / "registry" / "knowledge-graph.json")
    kg = KnowledgeGraph()
    existing = {}
    if graph_path.exists():
        try:
            existing = json.loads(graph_path.read_text(encoding="utf-8"))
        except Exception:
            existing = {}
    for e in existing.get("entities", []):
        kg.add_entity(KnowledgeEntity(id=e["id"], type=e["type"], metadata=e.get("metadata", {})))
    for r in existing.get("relations", []):
        kg.add_relation(Relation(from_id=r["from"], to_id=r["to"], relation=r["relation"]))
    if skill_id not in kg.entities:
        kg.add_entity(KnowledgeEntity(skill_id, "skill", {"version": version, "status": "registered"}))
        kg.add_relation(Relation(skill_id, "seh-registry", "registered_in"))
        kg.add_relation(Relation(skill_id, "seh-runtime", "loaded_in"))
    payload = {
        "seh_version": "1.0.0",
        "updated_at": date.today().isoformat(),
        "entities": [{"id": e.id, "type": e.type, "metadata": e.metadata} for e in kg.entities.values()],
        "relations": [{"from": r.from_id, "to": r.to_id, "relation": r.relation} for r in kg.relations],
    }
    graph_path.parent.mkdir(parents=True, exist_ok=True)
    graph_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[6] graph: entities={len(payload['entities'])} relations={len(payload['relations'])} -> {graph_path}")

    # 7) 部署确认
    print(f"[7] deploy: {skill_id} -> registered + loaded in SEH")
    print("=" * 60)
    print(f"SEH pipeline DONE for {skill_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
