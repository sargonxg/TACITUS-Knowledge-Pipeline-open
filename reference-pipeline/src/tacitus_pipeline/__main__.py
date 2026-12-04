"""Validate sources, inspect changes and build reusable task context."""
import argparse
import json
from pathlib import Path
from .core import PipelineError, build, load_collection, validate, write_bundle
from .interchange import app_bundle, collection_diff
from .selection import select_layer
from .standards import standards_graph

EXAMPLE = """examples:
  build:
    PYTHONPATH=src python -m tacitus_pipeline build \\
      --input examples/assessment/collection.json \\
      --ontology ontology/policy.json \\
      --layer layers/assessment-evidence.json \\
      --question "Map assessment evidence and review roles." \\
      --output build/assessment
  validate:
    PYTHONPATH=src python -m tacitus_pipeline validate \\
      --input examples/assessment/collection.json \\
      --ontology ontology/policy.json
  diff:
    PYTHONPATH=src python -m tacitus_pipeline diff \\
      --before examples/assessment/collection.json \\
      --after examples/assessment/collection.json
"""


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=EXAMPLE,
    )
    parser.add_argument('command', choices=['build', 'validate', 'diff'], help='build outputs, validate one manifest, or diff two manifests')
    parser.add_argument('--input', type=Path, help='collection JSON for build/validate')
    parser.add_argument('--ontology', type=Path, help='ontology JSON for build/validate')
    parser.add_argument('--layer', type=Path, help='semantic layer JSON for build')
    parser.add_argument('--question', help='bounded analytical question for build')
    parser.add_argument('--budget', type=int, default=24000, help='maximum UTF-8 byte size for capsule.json (default: 24000)')
    parser.add_argument('--output', type=Path, help='output directory for build results')
    parser.add_argument('--before', type=Path, help='baseline collection JSON for diff')
    parser.add_argument('--after', type=Path, help='candidate collection JSON for diff')
    parser.add_argument('--selection', choices=['authored', 'bm25', 'graph'], default='authored', help='layer selection mode (default: authored)')
    parser.add_argument('--app-export', action='store_true', help='include App import bundle and standards JSON-LD output')
    parser.add_argument('--force', action='store_true', help='replace existing output files')
    args = parser.parse_args()
    try:
        if args.command == 'diff':
            if not args.before or not args.after:
                parser.error('diff requires --before and --after collection manifests')
            result = collection_diff(load_collection(args.before), load_collection(args.after))
        else:
            if not args.input or not args.ontology:
                parser.error(f'{args.command} requires --input and --ontology')
            data = load_collection(args.input)
            ontology = json.loads(args.ontology.read_text(encoding='utf-8'))
            sources, entities, statements = validate(data, ontology)
            result = {'valid': True, 'sources': len(sources), 'entities': len(entities), 'statements': len(statements), 'model_calls': 0}
            if args.command == 'build':
                missing = [name for name, value in [('--layer', args.layer), ('--question', args.question), ('--output', args.output)] if not value]
                if missing:
                    parser.error('build requires --layer, --question and --output; missing: ' + ', '.join(missing))
                layer = json.loads(args.layer.read_text(encoding='utf-8'))
                explanation = None
                if args.selection != 'authored':
                    layer, explanation = select_layer(data, ontology, layer, args.question, mode=args.selection)
                bundle = build(data, ontology, layer, question=args.question, budget=args.budget)
                if explanation:
                    bundle['selection.json'] = explanation
                if args.app_export:
                    bundle['app-bundle.json'] = app_bundle(data, ontology, layer, question=args.question, budget=args.budget)
                    bundle['standards.jsonld'] = standards_graph(data, ontology, layer)
                write_bundle(bundle, args.output, force=args.force)
                result = bundle['receipt.json']
    except (PipelineError, OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'Pipeline refused: {error}\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
