.PHONY: deps lint

deps:
	python -m pip install -r requirements.txt -r test_requirements.txt

lint:
	python -m flake8 hello_world test

run:
	python main.py

.PHONY: test
test:
	python -m pytest --verbose -s

.PHONY: run docker_build docker_run test_smoke

docker_build:
	docker build -t hello-world-printer .

docker_run: docker_build
	docker run --name hello-world-printer-dev -p 5000:5000 -d hello-world-printer

test_smoke:
	curl --fail --silent --show-error --retry 10 --retry-all-errors --max-time 5 --retry-delay 1 http://127.0.0.1:5000/

TAGNAME ?= latest
TAG ?= $(USERNAME)/hello-world-printer:$(TAGNAME)
export TAG

.PHONY: docker_push
docker_push: docker_build
	@set -eu; \
	: "$${USERNAME:?Missing Docker Hub username}" "$${DOCKER_PASSWORD:?Missing Docker Hub token}"; \
	export DOCKER_CONFIG=$$(mktemp -d); \
	trap 'docker logout >/dev/null 2>&1 || true; rm -f "$$DOCKER_CONFIG/config.json"; rmdir "$$DOCKER_CONFIG"' EXIT; \
	printf '%s' "$$DOCKER_PASSWORD" | docker login --username "$$USERNAME" --password-stdin; \
	docker tag hello-world-printer "$$TAG"; \
	docker push "$$TAG"
