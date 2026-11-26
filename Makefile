PYTHON ?= python3

.PHONY: all build test check serve clean verify

all: verify

build:
	$(PYTHON) tools/build_site.py

test:
	$(PYTHON) -m unittest discover -s tests -v

check: build
	$(PYTHON) tools/check_site.py

serve: build
	$(PYTHON) -m http.server 8000 --directory site

clean:
	rm -rf site

verify: check test
