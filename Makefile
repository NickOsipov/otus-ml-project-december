-include .env

service:
	uvicorn src.app:app --reload --port 8000

train:
	docker run --rm -v ./models:/app/models --name "$(CONTAINER_NAME)-train" $(CONTAINER_NAME) uv run python3 src/train.py

build:
	docker build -t otus-ml-project-december .

run:
	docker run -p 8000:8000 --name $(CONTAINER_NAME) $(CONTAINER_NAME)

stop:
	docker stop $(CONTAINER_NAME)
	docker rm $(CONTAINER_NAME)

exec:
	docker exec -it $(CONTAINER_NAME) bash