FROM python:3.12-slim
WORKDIR /app
# Wheels are produced by the build step (common library + this service) before the image step runs
COPY shared/python-common/dist/*.whl /wheels/
COPY python-payment-service/dist/*.whl /wheels/
RUN pip install --no-cache-dir --no-index /wheels/*.whl && rm -rf /wheels
ENTRYPOINT ["python", "-m", "payment_service.main"]
