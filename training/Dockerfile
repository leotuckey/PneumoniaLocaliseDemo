FROM pytorch/pytorch:2.2.0-cuda12.1-cudnn8-runtime
WORKDIR /opt/training
COPY pyproject.toml .
RUN pip install --no-cache-dir .
COPY . .
ENTRYPOINT ["bash", "scripts/entrypoint.sh"]
