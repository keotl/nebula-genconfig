#!/bin/sh
# Add missing __init__.py files in test dir.
find test -type d -not -name "__pycache__" -exec touch "{}/__init__.py" \;
export PYTHONPATH=$(pwd)/src:$PYTHONPATH
python -m unittest discover
