.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1930 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1930 demo
grafico:
	./bin/ara1930 grafico assets/grafico.svg
serve:
	./bin/ara1930 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1930 grafico /tmp/ara1930-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1930-grafico-check.svg
	./bin/ara1930 demo > /dev/null
	./bin/ara1930 cake exemplo/bolo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
