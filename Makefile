.PHONY: check packets paper clean
PYTHON ?= python3
check:
	$(PYTHON) -m unittest discover -s tests -v
	$(PYTHON) scripts/check_sources.py
packets:
	$(PYTHON) scripts/packets.py
paper:
	latexmk -norc -r .latexmkrc papers/catres-ai.tex
clean:
	latexmk -norc -r .latexmkrc -c papers/catres-ai.tex
