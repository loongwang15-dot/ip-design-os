import copy
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts/project_runtime.py'
spec = importlib.util.spec_from_file_location('project_runtime', SCRIPT)
runtime = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runtime)

def request(key='comic', inputs=None, output=None, text=False):
    return {'project': 'test', 'user_request': 'A fixture request, not a live production task', 'mode': 'DIRECT',
            'tasks': [{'task_id': 'T1', 'capability': key, 'inputs': inputs or {}, 'output_spec': output or {}, 'contains_text': text}]}

MASTER = {'id': 'IP1', 'version': '2.3', 'confirmation': 'TEST FIXTURE ONLY'}

class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.scratch = Path(os.environ.get('IPOS_TEST_TMP_ROOT', str(Path.cwd() / '.ipos-test-tmp'))).resolve()
        self.scratch.mkdir(parents=True, exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(dir=self.scratch)
        self.base = Path(self.tmp.name)

    def tearDown(self):
        self.base.resolve().relative_to(self.scratch)
        self.tmp.cleanup()

    def ready(self):
        ledger = runtime.make_plan(request(inputs={'ip_master': MASTER, 'script': 'fixture story'}, text=True), self.base)
        data = b'fixture artifact, not a visual quality test'
        output = self.base / 'artifact.txt'
        output.write_bytes(data)
        value = runtime.sha(output)
        task = ledger['tasks'][0]
        task['outputs'] = [{'path': 'artifact.txt', 'sha256': value, 'ip_master_version': '2.3'}]
        checks = {k: {'status': 'PASS', 'evidence': 'TEST FIXTURE ONLY'} for k in task['qa_required']}
        report = {'task_id': 'T1', 'output_sha256': [value], 'result': 'PASS', 'checks': checks, 'unresolved': []}
        (self.base / 'qa.json').write_text(json.dumps(report), encoding='utf-8')
        task['qa_report'] = 'qa.json'
        task['acceptance'] = {'confirmed': True, 'basis': 'TEST FIXTURE ONLY', 'output_sha256': [value]}
        ledger['state'] = 'AWAIT_ACCEPTANCE'
        return ledger, report

    def test_comic_count_and_version_not_hardcoded(self):
        value = runtime.make_plan(request(inputs={'ip_master': MASTER, 'story': 'fixture'}, output={'panel_count': 6}), self.base)
        task = value['tasks'][0]
        self.assertEqual(task['routing_card']['output_spec']['panel_count'], 6)
        self.assertEqual(task['context_packet']['ip_master_version'], '2.3')

    def test_missing_input_waits(self):
        value = runtime.make_plan(request(), self.base)
        self.assertEqual(value['state'], 'WAITING_INPUT')
        self.assertTrue(value['tasks'][0]['missing'])

    def test_nonexistent_input_file_waits(self):
        value = runtime.make_plan(request('photo-editorial', {'reference_image': {'path': 'missing.png'}}), self.base)
        self.assertEqual(value['state'], 'WAITING_INPUT')

    def test_unknown_and_archived_rejected(self):
        for key in ('not-a-capability', 'ip-extension-workflow-master', 'qa-framework'):
            with self.subTest(key=key), self.assertRaises(ValueError):
                runtime.make_plan(request(key), self.base)

    def test_discussion_does_not_produce(self):
        value = request('illustration', {'brief': 'fixture'})
        value['mode'] = 'DISCUSSION'
        with self.assertRaises(ValueError):
            runtime.make_plan(value, self.base)

    def test_gif_routes_are_distinct(self):
        keys = ('ip-gif', 'meme-pack', 'photo-stickers')
        defs = [runtime.make_plan(request(k, {'ip_master': MASTER, 'static_stickers': ['fixture'], 'reference_image': {'path': str(self.base / 'missing')}, 'text_concept': 'fixture'}), self.base)['tasks'][0]['routing_card']['primary_definition'] for k in keys]
        self.assertEqual(len(set(defs)), 3)

    def test_missing_outputs_qa_acceptance_cannot_complete(self):
        ledger = runtime.make_plan(request(inputs={'ip_master': MASTER, 'script': 'fixture'}), self.base)
        self.assertTrue(runtime.check_ledger(ledger, self.base))

    def test_matching_evidence_passes_without_claiming_visual_qa(self):
        ledger, _ = self.ready()
        self.assertEqual(runtime.check_ledger(ledger, self.base), [])

    def test_output_change_invalidates_qa(self):
        ledger, _ = self.ready()
        (self.base / 'artifact.txt').write_bytes(b'changed')
        errors = runtime.check_ledger(ledger, self.base)
        self.assertTrue(any('changed since' in x for x in errors))
        self.assertTrue(any('different outputs' in x for x in errors))

    def test_old_master_version_rejected(self):
        ledger, _ = self.ready()
        ledger['tasks'][0]['outputs'][0]['ip_master_version'] = '1.0'
        self.assertTrue(any('stale output' in x for x in runtime.check_ledger(ledger, self.base)))

    def test_p0_p1_rejected(self):
        for severity in ('P0', 'P1'):
            ledger, report = self.ready()
            report['unresolved'] = [{'severity': severity}]
            (self.base / 'qa.json').write_text(json.dumps(report), encoding='utf-8')
            self.assertTrue(any('not releasable' in x for x in runtime.check_ledger(ledger, self.base)))

    def test_required_text_qa_cannot_be_na(self):
        ledger, report = self.ready()
        report['checks']['TEXT'] = {'status': 'N/A', 'reason': 'fixture', 'evidence': 'fixture'}
        (self.base / 'qa.json').write_text(json.dumps(report), encoding='utf-8')
        self.assertTrue(any('TEXT cannot be N/A' in x for x in runtime.check_ledger(ledger, self.base)))

    def test_user_acceptance_must_match_output(self):
        ledger, _ = self.ready()
        ledger['tasks'][0]['acceptance']['output_sha256'] = ['old']
        self.assertTrue(any('acceptance' in x for x in runtime.check_ledger(ledger, self.base)))

    def test_cover_and_motion_confirmation_gates(self):
        for key in ('report', 'ip-gif'):
            value = runtime.make_plan(request(key, {'ip_master': MASTER, 'assets': ['fixture'], 'static_stickers': ['fixture']}), self.base)
            errors = runtime.check_ledger(value, self.base)
            self.assertTrue(any('not confirmed' in x for x in errors))

    def test_cli_plan_does_not_overwrite(self):
        req = self.base / 'request.json'
        req.write_text(json.dumps(request('illustration', {'brief': 'fixture'})), encoding='utf-8')
        ledger = self.base / 'runtime.json'
        args = [sys.executable, str(SCRIPT), 'plan', '--request', str(req), '--ledger', str(ledger)]
        self.assertEqual(subprocess.run(args, capture_output=True).returncode, 0)
        before = ledger.read_bytes()
        self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)
        self.assertEqual(ledger.read_bytes(), before)

    def test_cli_complete_checks_state_and_preserves_previous(self):
        ledger, _ = self.ready()
        path = self.base / 'runtime.json'
        ledger['state'] = 'PLANNED'
        path.write_text(json.dumps(ledger), encoding='utf-8')
        args = [sys.executable, str(SCRIPT), 'check', '--ledger', str(path), '--complete']
        self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)
        ledger['state'] = 'AWAIT_ACCEPTANCE'
        path.write_text(json.dumps(ledger), encoding='utf-8')
        before = path.read_bytes()
        self.assertEqual(subprocess.run(args, capture_output=True).returncode, 0)
        self.assertEqual(runtime.read(path)['state'], 'COMPLETED')
        backup = next(self.base.glob('runtime.json.before-complete-*'))
        self.assertEqual(json.loads(backup.read_text(encoding='utf-8')), json.loads(before))

    def test_removed_input_contract_still_blocks(self):
        ledger, _ = self.ready()
        ledger['tasks'][0]['context_packet']['inputs'].pop('script')
        ledger['tasks'][0]['missing'] = []
        self.assertTrue(any('no longer satisfied' in x for x in runtime.check_ledger(ledger, self.base)))

    def test_duplicate_tasks_rejected(self):
        req = request('illustration', {'brief': 'fixture'})
        req['tasks'].append(copy.deepcopy(req['tasks'][0]))
        with self.assertRaises(ValueError):
            runtime.make_plan(req, self.base)

if __name__ == '__main__':
    unittest.main(verbosity=2)
