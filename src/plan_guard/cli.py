import argparse
import sys
from .analyzer import PlanAnalyzer
from .version import __version__

def main():
    parser = argparse.ArgumentParser(description="Plan-Guard: Static analysis for Linux/Docker commands in work plans.")
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Analyze an Excel work plan')
    analyze_parser.add_argument('input_file', help='Path to input Excel file (e.g., plan.xlsx)')
    analyze_parser.add_argument('--output', '-o', help='Path to output Excel file', default='plan_checked.xlsx')

    # Version command
    parser.add_argument('--version', action='version', version=f'Plan-Guard {__version__}')

    args = parser.parse_args()

    if args.command == 'analyze':
        analyzer = PlanAnalyzer()
        try:
            analyzer.analyze_plan(args.input_file, args.output)
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
