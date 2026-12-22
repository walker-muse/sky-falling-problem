#!/usr/bin/env bash
set -euo pipefail
python3 sky_model.py
pdflatex -interaction=nonstopmode sky_falling_problem.tex
pdflatex -interaction=nonstopmode sky_falling_problem.tex
