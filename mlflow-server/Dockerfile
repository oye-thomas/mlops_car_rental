FROM ghcr.io/mlflow/mlflow:v3.17.1

# Install uv
COPY --from=ghcr.io/astral-sh/uv:0.9.9 /uv /uvx /bin/

# Install additional dependencies
RUN uv pip install --system \
    boto3 \
    "psycopg[binary]"

# Hugging Face Spaces port
EXPOSE 7860

# Start MLflow server
CMD ["sh", "-c", "exec mlflow server \
    --host 0.0.0.0 \
    --port 7860 \
    --backend-store-uri \"$BACKEND_STORE_URI\" \
    --artifacts-destination \"$ARTIFACT_STORE_URI\" \
    --allowed-hosts \"$MLFLOW_SERVER_ALLOWED_HOSTS\" \
    --cors-allowed-origins \"$MLFLOW_SERVER_CORS_ALLOWED_ORIGINS\""]