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
