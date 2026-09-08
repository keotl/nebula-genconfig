#!/bin/sh
ruff check src/ --fix
yapf --in-place --recursive src/ test/
