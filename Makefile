.PHONY: dashboard api train deploy teardown

dashboard:
	cd dashboard && npm run dev

api:
	cd api && uvicorn api.src.main:app --reload --port 8000

train-baseline:
	cd training && python -m training.src.runner_baseline

install-dashboard:
	cd dashboard && npm install

install-api:
	cd api && pip install -e ".[dev]"

install-training:
	cd training && pip install -e .

install: install-dashboard install-api install-training

deploy:
	bash scripts/deploy.sh

teardown:
	bash scripts/teardown.sh
