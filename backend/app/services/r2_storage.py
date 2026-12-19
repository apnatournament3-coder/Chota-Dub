import boto3
from botocore.config import Config

from app.core.config import settings


def r2_configured() -> bool:
    return bool(settings.r2_endpoint and settings.r2_access_key_id and settings.r2_secret_access_key and settings.r2_bucket_name)


def get_r2_client():
    if not r2_configured():
        raise RuntimeError("Cloudflare R2 is not configured. Set NEW R2 credentials in .env (server-side only).")
    return boto3.client(
        "s3",
        endpoint_url=settings.r2_endpoint,
        aws_access_key_id=settings.r2_access_key_id,
        aws_secret_access_key=settings.r2_secret_access_key,
        config=Config(signature_version="s3v4"),
        region_name="auto",
    )


def presign_put(object_key: str, content_type: str) -> str:
    client = get_r2_client()
    return client.generate_presigned_url(
        "put_object",
        Params={"Bucket": settings.r2_bucket_name, "Key": object_key, "ContentType": content_type},
        ExpiresIn=settings.r2_signed_url_ttl_seconds,
    )
