all:
	uv run main.py -h

clean:
	rm -rf .venv uv.lock
	find . -name "__pycache__" -exec rm -rf {} +

.PHONY: all clean
