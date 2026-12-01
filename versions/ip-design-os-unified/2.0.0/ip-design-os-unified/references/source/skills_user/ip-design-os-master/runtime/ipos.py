#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IP Design OS 运行时调度器 (ipos.py)
====================================
调度中枢实体化：路由卡 / Context Packet / 资产注册 / QA 记录 / Workflow State。

依据：ip-design-os-master 第 35 章「运行协议 RUN PROTOCOL」（R00 路由卡门禁 ~ R11 台账）
存储：默认本文件同目录 ipos_data/；可通过环境变量 IPOS_DATA_DIR 指定集中数据目录（UTF-8，不依赖对话记忆）

用法：
  python ipos.py init     <项目> [--ip IP] [--region 地区] [--industry 行业]
  python ipos.py route    <交付物> [--project 项目]
  python ipos.py packet   <项目>
  python ipos.py register <项目> --id X --name X --type X --source X [--version X] [--qa X] [--deps X]
  python ipos.py qa       <项目> --id X --result PASS|CONDITIONAL|REVISION|BLOCKED [--notes 说明]
  python ipos.py state    <项目> <状态> [--note 说明]
  python ipos.py list     <项目>
"""

import argparse
import json
import os
import sys
import datetime

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

DATA_DIR = os.environ.get("IPOS_DATA_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "ipos_data")

# ---------------------------------------------------------------------------
# 注册表：交付物 → 路由信息（对应 Master 第 9 章 + 9.1 扩展注册表 + 独立技能）
# ---------------------------------------------------------------------------
SKILL_REGISTRY = {
    "角色设定": {
        "primary": "ip-character-definition",
        "type": "独立 Asset / 规划前置",
        "planning": [],
        "deps": ["原图 / 设定文案"],
        "spec": "16:9 视觉化设定页（少文字·亮点优先）",
        "qa": ["身份/亮点/视觉转译", "页面文字精简", "事实与推演分离"],
    },
    "三视图": {
        "primary": "EXT-THREEVIEW",
        "type": "内置 Asset（extensions/EXT-THREEVIEW.md）",
        "planning": ["ip-character-definition", "ipos-visual-design-standard"],
        "deps": ["IP Master"],
        "spec": "正/侧/背 标准角色资产",
        "qa": ["结构完整（四肢/五官/头身比）", "IP 一致性", "文字纪律"],
    },
    "表情包": {
        "primary": "ipos-static-emoji",
        "type": "独立 Asset（已安装优先）",
        "planning": ["ip-character-definition", "ipos-visual-design-standard"],
        "deps": ["IP Master"],
        "spec": "默认 8 张 · 1:1 · 动作峰值 + 艺术大字",
        "qa": ["动作真实表达含义", "文字无错无乱码", "比例 1:1 / 人脸手势不被遮挡"],
    },
    "职业服装": {
        "primary": "EXT-WORKWEAR",
        "type": "内置 Asset（extensions/EXT-WORKWEAR.md）",
        "planning": ["ip-character-definition", "ipos-visual-design-standard"],
        "deps": ["IP Master", "三视图"],
        "spec": "行业×N 版（矿山/化工/建筑/快递等）",
        "qa": ["PPE 合规（不臆造标准）", "服装结构完整", "Highlight 载体关系", "IP 一致性"],
    },
    "色彩规范": {
        "primary": "EXT-COLOR",
        "type": "内置 Asset（extensions/EXT-COLOR.md）",
        "planning": ["ip-character-definition"],
        "deps": ["IP Master"],
        "spec": "主/辅/强调/中性 Token 表 + 调用规则",
        "qa": ["色值可锁定", "调用规则明确"],
    },
    "辅助图形": {
        "primary": "Master + ipos-visual-design-standard",
        "type": "内置/规则服务",
        "planning": ["ipos-visual-design-standard"],
        "deps": ["Visual Style Lock"],
        "spec": "图标集（数量固定·标注一一对应）",
        "qa": ["图标数量正确", "标注无重复", "视觉统一"],
    },
    "海报": {
        "primary": "EXT-POSTER",
        "type": "内置 Production（extensions/EXT-POSTER.md）",
        "planning": ["ip-character-definition", "ipos-visual-design-standard", "wip-resource-library(知识brief)"],
        "deps": ["IP Master", "职业服装(可选)", "辅助图形(可选)"],
        "spec": "系列 2–4 张 · 构图/镜头/光影差异化",
        "qa": ["视觉中心/标题层级", "系列差异化（反同质化）", "EXT-TEXTQA 文字质检"],
    },
    "条漫": {
        "primary": "ipos-comic",
        "type": "独立 Production（已安装优先）",
        "planning": ["ip-character-definition", "ipos-visual-design-standard", "wip-resource-library(知识brief)"],
        "deps": ["IP Master", "扩展配角"],
        "spec": "4 格叙事 · 镜头变化不循环",
        "qa": ["分镜/叙事完整", "对白逐字正确（严禁改写）", "主IP+配角行为关系"],
    },
    "GIF": {
        "primary": "ip-sticker-gif-batch",
        "type": "独立 Production（已安装优先）",
        "planning": ["ip-character-definition", "ipos-visual-design-standard"],
        "deps": ["IP Master", "表情包(可选)"],
        "spec": "动态表情/动作连贯",
        "qa": ["动作真实表达", "尺寸识别度"],
    },
    "周边": {
        "primary": "Master 阶段5（未注册独立能力，如实标注）",
        "type": "Master 直产",
        "planning": ["ip-character-definition", "ipos-visual-design-standard"],
        "deps": ["IP Master"],
        "spec": "产品×N 类（冰箱贴/水杯/抱枕/手提袋/停车牌）",
        "qa": ["产品结构/生产逻辑", "IP 适配度"],
    },
}

VALID_STATES = ["IDLE", "INTAKE", "ANALYSIS", "ASSET_CHECK", "ROUTING", "CONTEXT_BUILD",
                "EXECUTING", "QA", "REVISION", "AWAIT_CONFIRM", "CONFIRMED", "COMPLETED",
                "PAUSED", "TERMINATED"]

VALID_QA_RESULTS = ["PASS", "CONDITIONAL", "REVISION", "BLOCKED"]


def _path(project):
    return os.path.join(DATA_DIR, project + ".json")


def _load(project):
    if not os.path.exists(_path(project)):
        print(f"[错误] 项目 '{project}' 不存在，请先运行 init。")
        sys.exit(1)
    with open(_path(project), encoding="utf-8") as f:
        return json.load(f)


def _save(project, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(_path(project), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _new_project(ip, region, industry):
    return {
        "project": "",
        "ip": ip or "",
        "region": region or "",
        "industry": industry or "",
        "workflow_state": "IDLE",
        "state_history": [],
        "routing_cards": [],
        "context_packets": [],
        "assets": [],
        "qa_records": [],
        "created": _now(),
        "updated": _now(),
    }


def cmd_init(args):
    data = _new_project(args.ip, args.region, args.industry)
    data["project"] = args.project
    data["workflow_state"] = "INTAKE"
    data["state_history"].append({"state": "INTAKE", "time": _now(), "note": "项目初始化"})
    _save(args.project, data)
    print(f"[OK] 项目 '{args.project}' 已初始化（Workflow State: INTAKE）")


def cmd_route(args):
    deliverable = args.deliverable
    if deliverable not in SKILL_REGISTRY:
        print(f"[错误] 注册表无此交付物：{deliverable}")
        print("可用交付物：", " / ".join(SKILL_REGISTRY.keys()))
        sys.exit(1)
    reg = SKILL_REGISTRY[deliverable]
    card = {
        "deliverable": deliverable,
        "primary": reg["primary"],
        "type": reg["type"],
        "planning": reg["planning"],
        "required_inputs": [d for d in reg["deps"] if "可选" not in d],
        "optional_inputs": [d for d in reg["deps"] if "可选" in d],
        "spec": reg["spec"],
        "qa": reg["qa"],
        "time": _now(),
    }
    print("=" * 52)
    print("ROUTING CARD")
    print("=" * 52)
    print(f"最终交付物   : {card['deliverable']}")
    print(f"Primary Skill: {card['primary']}")
    print(f"调用方式     : {card['type']}")
    print(f"前置规划     : {('、'.join(card['planning'])) if card['planning'] else '无'}")
    print(f"Required     : {'、'.join(card['required_inputs'])}")
    print(f"Optional     : {'、'.join(card['optional_inputs']) if card['optional_inputs'] else '无'}")
    print(f"输出规格     : {card['spec']}")
    print(f"QA 清单      : {('；'.join(card['qa']))}")
    print("=" * 52)
    print("[提示] 生成前：① 先 Read 对应 skill 全文 → ② 按规格构造生成指令 → ③ 生成后按 QA 清单逐项验证")
    if args.project:
        data = _load(args.project)
        data["routing_cards"].append(card)
        data["updated"] = _now()
        _save(args.project, data)
        print(f"[已落盘] Routing Card → {args.project}.json (routing_cards)")


def cmd_packet(args):
    data = _load(args.project)
    pkt = {
        "PROJECT": data["project"],
        "IP MASTER": {"ip": data["ip"], "version": "v1.0（锁定）", "region": data["region"]},
        "IP DNA": {"不可变化": "面部/头身比/核心轮廓/主色逻辑/识别配饰", "可变化": "动作/场景/镜头/工装"},
        "CURRENT ASSETS": [a["id"] for a in data["assets"]],
        "WORKFLOW STATE": data["workflow_state"],
        "QA REQUIREMENTS": "QA-01~05 + EXT-TEXTQA + VISUAL_QA",
    }
    data["context_packets"].append({"packet": pkt, "time": _now()})
    data["updated"] = _now()
    _save(args.project, data)
    print("=" * 52)
    print("CONTEXT PACKET")
    print("=" * 52)
    print(f"项目        : {pkt['PROJECT']}")
    print(f"IP          : {pkt['IP MASTER']['ip']}（{pkt['IP MASTER']['version']}）")
    print(f"地区/行业   : {pkt['IP MASTER']['region']} / {data.get('industry', '')}")
    print(f"IP DNA 不可变: {pkt['IP DNA']['不可变化']}")
    print(f"IP DNA 可变  : {pkt['IP DNA']['可变化']}")
    print(f"当前资产    : {'、'.join(pkt['CURRENT ASSETS']) if pkt['CURRENT ASSETS'] else '无'}")
    print(f"Workflow    : {pkt['WORKFLOW STATE']}")
    print("=" * 52)
    print("[已落盘] Context Packet → context_packets")


def cmd_register(args):
    data = _load(args.project)
    asset = {
        "id": args.id,
        "name": args.name,
        "type": args.type,
        "source": args.source,
        "version": args.version or "v1.0",
        "status": "APPROVED",
        "qa": args.qa or "PASS",
        "deps": args.deps or "",
        "time": _now(),
    }
    data["assets"].append(asset)
    data["updated"] = _now()
    _save(args.project, data)
    print(f"[OK] 资产已注册：{asset['id']}｜{asset['name']}｜{asset['type']}｜{asset['version']}｜{asset['status']}")
    print("[提示] 用户最终验收通过后，将 status 更新为 LOCKED（见 state/qa 与手动维护）")


def cmd_qa(args):
    if args.result not in VALID_QA_RESULTS:
        print(f"[错误] result 必须是 {'/'.join(VALID_QA_RESULTS)}")
        sys.exit(1)
    data = _load(args.project)
    rec = {"asset_id": args.id, "result": args.result, "notes": args.notes or "", "time": _now()}
    data["qa_records"].append(rec)
    for a in data["assets"]:
        if a["id"] == args.id:
            a["qa"] = args.result
    data["updated"] = _now()
    _save(args.project, data)
    print(f"[OK] QA 记录：{args.id} → {args.result}{('（' + args.notes + '）') if args.notes else ''}")


def cmd_state(args):
    if args.state not in VALID_STATES:
        print(f"[错误] 状态必须是 14 态之一：{'/'.join(VALID_STATES)}")
        sys.exit(1)
    data = _load(args.project)
    data["workflow_state"] = args.state
    data["state_history"].append({"state": args.state, "time": _now(), "note": args.note or ""})
    data["updated"] = _now()
    _save(args.project, data)
    print(f"[OK] Workflow State → {args.state}{('（' + args.note + '）') if args.note else ''}")


def cmd_list(args):
    data = _load(args.project)
    print("=" * 52)
    print(f"项目：{data['project']}  |  IP：{data['ip']}  |  状态：{data['workflow_state']}")
    print("-" * 52)
    if not data["assets"]:
        print("（暂无资产）")
    for a in data["assets"]:
        print(f"  {a['id']:28s} {a['name']:22s} {a['type']:18s} {a['version']:6s} {a['status']}")
    print("-" * 52)
    print("QA 记录：")
    for r in data["qa_records"]:
        print(f"  {r['asset_id']} → {r['result']} {r['time']}")
    print("-" * 52)
    print("状态轨迹：")
    for h in data["state_history"]:
        print(f"  {h['state']:16s} {h['time']}  {h['note']}")


def main():
    p = argparse.ArgumentParser(description="IP Design OS 运行时调度器")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("init", help="初始化项目")
    sp.add_argument("project")
    sp.add_argument("--ip", default="")
    sp.add_argument("--region", default="")
    sp.add_argument("--industry", default="")

    sp = sub.add_parser("route", help="输出并落盘路由卡")
    sp.add_argument("deliverable")
    sp.add_argument("--project", default="")

    sp = sub.add_parser("packet", help="组装并落盘 Context Packet")
    sp.add_argument("project")

    sp = sub.add_parser("register", help="注册资产")
    sp.add_argument("project")
    sp.add_argument("--id", required=True)
    sp.add_argument("--name", required=True)
    sp.add_argument("--type", required=True)
    sp.add_argument("--source", required=True)
    sp.add_argument("--version", default="")
    sp.add_argument("--qa", default="")
    sp.add_argument("--deps", default="")

    sp = sub.add_parser("qa", help="记录 QA")
    sp.add_argument("project")
    sp.add_argument("--id", required=True)
    sp.add_argument("--result", required=True, choices=VALID_QA_RESULTS)
    sp.add_argument("--notes", default="")

    sp = sub.add_parser("state", help="更新 Workflow State")
    sp.add_argument("project")
    sp.add_argument("state", choices=VALID_STATES)
    sp.add_argument("--note", default="")

    sp = sub.add_parser("list", help="列出项目资产与记录")
    sp.add_argument("project")

    args = p.parse_args()
    {"init": cmd_init, "route": cmd_route, "packet": cmd_packet,
     "register": cmd_register, "qa": cmd_qa, "state": cmd_state,
     "list": cmd_list}[args.cmd](args)


if __name__ == "__main__":
    main()
