import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args, check=False):
    env = os.environ.copy()
    env['PYTHONPATH'] = str(ROOT / 'src')
    return subprocess.run(
        [sys.executable, '-m', 'tacitus_pipeline', *args],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=check,
    )


class CliTests(unittest.TestCase):
    def test_help_includes_verified_examples(self):
        result = run_cli('--help')
        self.assertEqual(result.returncode, 0)
        self.assertIn('examples:', result.stdout)
        self.assertIn('examples/assessment/collection.json', result.stdout)
        self.assertIn('validate', result.stdout)
        self.assertIn('diff', result.stdout)

    def test_build_names_missing_required_flags(self):
        result = run_cli(
            'build',
            '--input', 'examples/assessment/collection.json',
            '--ontology', 'ontology/policy.json',
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn('missing: --layer, --question, --output', result.stderr)

    def test_validate_refusal_is_command_specific(self):
        result = run_cli('validate', '--input', 'examples/assessment/collection.json')
        self.assertEqual(result.returncode, 2)
        self.assertIn('validate requires --input and --ontology', result.stderr)

    def test_pipeline_refusal_prefix_for_bad_collection(self):
        with tempfile.TemporaryDirectory() as directory:
            bad = Path(directory) / 'bad.json'
            bad.write_text(json.dumps({'sources': 'bad'}), encoding='utf-8')
            result = run_cli('validate', '--input', str(bad), '--ontology', 'ontology/policy.json')
        self.assertEqual(result.returncode, 2)
        self.assertIn('Pipeline refused:', result.stderr)
        self.assertIn('Use identified source records.', result.stderr)

    def test_validate_fixture_succeeds(self):
        result = run_cli(
            'validate',
            '--input', 'examples/assessment/collection.json',
            '--ontology', 'ontology/policy.json',
            check=True,
        )
        payload = json.loads(result.stdout)
        self.assertTrue(payload['valid'])
        self.assertEqual(payload['sources'], 2)
        self.assertEqual(payload['model_calls'], 0)


if __name__ == '__main__':
    unittest.main()
