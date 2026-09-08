#!/bin/sh
export PYTHONPATH=$(pwd)/src:$PYTHONPATH
coverage run --source="./src" -m unittest discover
coverage html
