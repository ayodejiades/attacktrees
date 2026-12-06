ROPS_HOME ?= /Users/nifemi/researchops

reproduce: run analyze figures claims lint preflight

run:
	ROPS_HTTP_TIMEOUT=900 rops-run grid .

figures:
	PYTHONPATH=$(ROPS_HOME) uv run --with matplotlib python3 analysis/figures.py

analyze:
	@for f in $$(ls analysis/*.py 2>/dev/null | grep -v '/figures\.py$$' | sort); do \
		echo "== $$f"; PYTHONPATH=$(ROPS_HOME) python3 $$f || exit 1; \
	done

claims:
	rops-claims build .

lint:
	rops-lint paper/paper.md

preflight:
	rops-preflight .

guard:
	rops-guard check .

.PHONY: reproduce run figures analyze claims lint preflight guard
