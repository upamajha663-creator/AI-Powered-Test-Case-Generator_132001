import argparse
from generator.test_generator import create_test_file

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--story", required=True)
    parser.add_argument("--output", default="output/tests/test_generated.py")

    args = parser.parse_args()

    create_test_file(args.story, args.output)

if __name__ == "__main__":
    main()