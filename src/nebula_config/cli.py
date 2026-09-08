import argparse
import logging
import sys

from nebula_config.commands.generate import generate_config_command

parser = argparse.ArgumentParser(prog='nebula-genconfig')

parser.add_argument('-c',
                    '--config',
                    help="Config file to load (.toml)",
                    dest="config_file")
parser.add_argument("-o",
                    "--output-dir",
                    help="output directory",
                    dest="output_dir")


def main():
    logging.basicConfig(stream=sys.stdout,
                        level=logging.INFO,
                        format="%(message)s")
    args = parser.parse_args(sys.argv[1:])
    generate_config_command(args.config_file, args.output_dir)
