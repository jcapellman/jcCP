import sys
import argparse
from pipeline.pipeline import Pipeline

def main():
	parser = argparse.ArgumentParser(description='Run a configurable pipeline.')
	parser.add_argument('config', type=str, help='Path to pipeline JSON config')
	parser.add_argument('input', type=str, help='Path to input data file')
	args = parser.parse_args()

	pipeline = Pipeline(args.config, args.input)
	pipeline.run()

if __name__ == '__main__':
	main()