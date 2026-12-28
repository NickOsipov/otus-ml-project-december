service:
	uvicorn src.app:app --reload --port 8000

train:
	PYTHONPATH=. uv run python3 src/train.py

build:
	docker build -t otus-ml-project-december .