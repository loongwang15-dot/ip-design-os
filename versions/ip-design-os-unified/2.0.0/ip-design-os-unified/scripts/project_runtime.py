"""Local planning and completion evidence checks. Does not generate or judge visuals."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def resolve_path(value, base):
    p = Path(value)
    return p.resolve() if p.is_absolute() else (base / p).resolve()

def validate_input_files(inputs, base):
    # Only inspect explicit path-bearing values; text briefs are allowed.
    failures = []
    for key, value in inputs.items():
        values = value if isinstance(value, list) else [value]
        for part in values:
            if isinstance(part, dict) and 'path' in part:
                if not part['path'] or not resolve_path(part['path'], base).is_file():
                    failures.append(f'{key}: missing file {part.get("path")}')
    return failures

def make_plan(request, base):
    caps = read(ROOT / 'references/capabilities.json')
    if request.get('mode') == 'DISCUSSION':
        raise ValueError('DISCUSSION does not start production or a project ledger')
    if not request.get('project') or not request.get('user_request'):
        raise ValueError('project and user_request are required')
    tasks = request.get('tasks', [])
    if not tasks:
        raise ValueError('At least one requested task is required')
    ids, records = set(), []
    for task in tasks:
        task_id, key = task.get('task_id'), task.get('capability')
        if not isinstance(task_id, str) or not task_id or task_id in ids:
            raise ValueError('task_id must be nonempty and unique')
        ids.add(task_id)
        if key not in caps:
            raise ValueError(f'Unsupported capability: {key}')
        cap = caps[key]
        inputs = task.get('inputs', {})
        if not isinstance(inputs, dict):
            raise ValueError('inputs must be an object')
        missing = [k for k in cap['required_inputs'] if not inputs.get(k)]
        if cap['one_of_inputs'] and not any(inputs.get(k) for k in cap['one_of_inputs']):
            missing.append('one of: ' + ', '.join(cap['one_of_inputs']))
        master = inputs.get('ip_master')
        if 'ip_master' in cap['required_inputs']:
            if not isinstance(master, dict) or not master.get('id') or not master.get('version') or not master.get('confirmation'):
                missing.append('ip_master.id/version/confirmation')
        missing += validate_input_files(inputs, base)
        output = dict(cap['defaults'], **task.get('output_spec', {}))
        if key == 'meme-pack' and output.get('count') not in (16, 24):
            raise ValueError('meme-pack route is for 16/24 items; self-use counts need an explicit module plan')
        definition = ROOT / cap['definition']
        if not definition.is_file():
            raise ValueError(f'Missing definition: {definition}')
        qa = ['QA-01', 'QA-02', 'QA-03', 'QA-04', 'QA-05']
        if task.get('contains_text'):
            qa.append('TEXT')
        if key in ('ip-gif', 'meme-pack', 'photo-stickers'):
            qa.append('GIF')
        records.append({
            'task_id': task_id, 'capability': key, 'state': 'WAITING_INPUT' if missing else 'PLANNED',
            'missing': missing, 'routing_card': {'primary_definition': cap['definition'],
                'definition_sha256': sha(definition), 'output_spec': output, 'qa_required': qa},
            'context_packet': {'inputs': inputs, 'ip_master_version': master.get('version') if isinstance(master, dict) else None},
            'qa_required': qa, 'module_gates': {k: None for k in cap['extra_gates']},
            'contains_text': bool(task.get('contains_text')),
            'outputs': [], 'qa_report': None, 'acceptance': None, 'retry_count': 0,
            'module_state': None,
        })
    return {'schema_version': '0.1.0', 'skill_version': '0.1.0',
            'project': request['project'], 'user_request': request['user_request'],
            'mode': request.get('mode', 'DIRECT'), 'created': datetime.now(timezone.utc).isoformat(),
            'state': 'WAITING_INPUT' if any(t['missing'] for t in records) else 'PLANNED',
            'tasks': records, 'change_requests': [], 'events': []}

def check_ledger(ledger, base):
    errors = []
    tasks = ledger.get('tasks', [])
    if not tasks:
        return ['No requested tasks']
    ids = [t.get('task_id') for t in tasks]
    if any(not x for x in ids) or len(ids) != len(set(ids)):
        errors.append('Invalid or duplicate task IDs')
    caps = read(ROOT / 'references/capabilities.json')
    for task in tasks:
        ident = task.get('task_id', '?')
        key = task.get('capability')
        if key not in caps:
            errors.append(f'{ident}: unsupported capability')
            continue
        if task.get('missing'):
            errors.append(f'{ident}: unresolved inputs')
        cap = caps[key]
        card = task.get('routing_card', {})
        definition = ROOT / cap['definition']
        if card.get('primary_definition') != cap['definition'] or card.get('definition_sha256') != sha(definition):
            errors.append(f'{ident}: routing/source identity changed')
        inputs = task.get('context_packet', {}).get('inputs', {})
        if not isinstance(inputs, dict):
            errors.append(f'{ident}: invalid input object')
            continue
        if any(not inputs.get(k) for k in cap['required_inputs']) or (cap['one_of_inputs'] and not any(inputs.get(k) for k in cap['one_of_inputs'])):
            errors.append(f'{ident}: required input contract no longer satisfied')
        errors.extend(f'{ident}: {e}' for e in validate_input_files(inputs, base))
        version = task.get('context_packet', {}).get('ip_master_version')
        if 'ip_master' in cap['required_inputs']:
            master = inputs.get('ip_master', {})
            if not isinstance(master, dict) or not version or master.get('version') != version or not master.get('confirmation'):
                errors.append(f'{ident}: invalid Master version/confirmation')
        for gate in cap['extra_gates']:
            proof = task.get('module_gates', {}).get(gate)
            if not isinstance(proof, dict) or proof.get('confirmed') is not True or not proof.get('basis'):
                errors.append(f'{ident}: {gate} not confirmed')
        outputs = task.get('outputs', [])
        if not outputs:
            errors.append(f'{ident}: no actual outputs')
        hashes = []
        seen_paths = set()
        for item in outputs:
            path = resolve_path(item.get('path', ''), base)
            if path in seen_paths:
                errors.append(f'{ident}: duplicate output file')
            seen_paths.add(path)
            if not path.is_file():
                errors.append(f'{ident}: output file missing')
                continue
            value = sha(path)
            if value != item.get('sha256'):
                errors.append(f'{ident}: output changed since registration')
            hashes.append(value)
            if version and item.get('ip_master_version') != version:
                errors.append(f'{ident}: stale output Master version')
        report_ref = task.get('qa_report')
        report = None
        if report_ref:
            path = resolve_path(report_ref, base)
            if path.is_file():
                try:
                    report = read(path)
                except (ValueError, OSError):
                    errors.append(f'{ident}: invalid QA report')
        if not isinstance(report, dict):
            errors.append(f'{ident}: no actual QA report')
            continue
        if report.get('task_id') != ident or sorted(report.get('output_sha256', [])) != sorted(hashes):
            errors.append(f'{ident}: QA report bound to different outputs/task')
        if report.get('result') not in ('PASS', 'CONDITIONAL PASS') or any(x.get('severity') in ('P0', 'P1') for x in report.get('unresolved', [])):
            errors.append(f'{ident}: QA not releasable')
        checks = report.get('checks', {})
        required = set(task.get('qa_required', [])) | {'QA-01', 'QA-02', 'QA-03', 'QA-04', 'QA-05'}
        if key in ('ip-gif', 'meme-pack', 'photo-stickers'):
            required.add('GIF')
        if task.get('contains_text'):
            required.add('TEXT')
        for name in required:
            check = checks.get(name, {})
            status = check.get('status')
            if status not in ('PASS', 'N/A', 'CONDITIONAL') or not check.get('evidence'):
                errors.append(f'{ident}: unverified QA {name}')
            if status == 'N/A' and not check.get('reason'):
                errors.append(f'{ident}: missing N/A reason {name}')
            if name == 'QA-01' and status == 'N/A':
                errors.append(f'{ident}: output structure cannot be N/A')
            if name in ('TEXT', 'GIF') and status == 'N/A':
                errors.append(f'{ident}: required {name} cannot be N/A')
            if status == 'CONDITIONAL' and report.get('result') != 'CONDITIONAL PASS':
                errors.append(f'{ident}: conditional check conflicts with PASS report')
        acceptance = task.get('acceptance') or {}
        if acceptance.get('confirmed') is not True or not acceptance.get('basis') or sorted(acceptance.get('output_sha256', [])) != sorted(hashes):
            errors.append(f'{ident}: no matching user acceptance evidence')
    return errors

def write_new(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    plan = sub.add_parser('plan')
    plan.add_argument('--request', type=Path, required=True)
    plan.add_argument('--ledger', type=Path, required=True)
    check = sub.add_parser('check')
    check.add_argument('--ledger', type=Path, required=True)
    check.add_argument('--complete', action='store_true')
    args = p.parse_args()
    if args.command == 'plan':
        # Relative file references must use the future ledger's parent.
        value = make_plan(read(args.request), args.ledger.resolve().parent)
        write_new(args.ledger, value)
        print(json.dumps({'state': value['state'], 'ledger': str(args.ledger.resolve())}, ensure_ascii=False))
        return
    value = read(args.ledger)
    errors = check_ledger(value, args.ledger.resolve().parent)
    if args.complete and value.get('state') != 'AWAIT_ACCEPTANCE':
        errors.append('Completion requires AWAIT_ACCEPTANCE state')
    if errors:
        print(json.dumps({'status': 'BLOCKED', 'errors': errors}, ensure_ascii=False))
        raise SystemExit(1)
    if args.complete:
        # Preserve the prior ledger before any mutation.
        backup = args.ledger.with_name(args.ledger.name + '.before-complete-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f') + '.json')
        write_new(backup, value)
        value['state'] = 'COMPLETED'
        value['events'].append({'event': 'evidence_completion_checked', 'time': datetime.now(timezone.utc).isoformat()})
        tmp = args.ledger.with_name(args.ledger.name + '.tmp')
        write_new(tmp, value)
        tmp.replace(args.ledger)
    print(json.dumps({'status': 'EVIDENCE_CHECK_PASS', 'state': value['state'], 'visual_judgment': 'NOT_PERFORMED'}, ensure_ascii=False))

if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(json.dumps({'status': 'ERROR', 'reason': str(error)}, ensure_ascii=False))
        sys.exit(1)
