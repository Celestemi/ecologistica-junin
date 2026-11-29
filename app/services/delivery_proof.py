"""Validación de comprobantes raster privados; nunca se sirven como contenido activo."""

import base64
import binascii
import io
import warnings

from PIL import Image

MAX_PROOF_BYTES = 2 * 1024 * 1024


def decode_proof(value: str) -> tuple[str, bytes]:
    try:
        header, encoded = value.split(",", 1)
        mime = header.removeprefix("data:").removesuffix(";base64")
        if header != f"data:{mime};base64" or mime not in {"image/png", "image/jpeg", "image/webp"}:
            raise ValueError("Formato de comprobante no permitido.")
        raw = base64.b64decode(encoded, validate=True)
        if not raw or len(raw) > MAX_PROOF_BYTES:
            raise ValueError("El comprobante debe ocupar como máximo 2 MiB.")
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(io.BytesIO(raw)) as picture:
                if Image.MIME.get(picture.format) != mime or picture.width * picture.height > 16_000_000:
                    raise ValueError("Imagen de comprobante inválida o demasiado grande.")
                picture.verify()
        return mime, raw
    except (ValueError, binascii.Error, OSError, SyntaxError, Image.DecompressionBombError, Image.DecompressionBombWarning) as exc:
        raise ValueError("Comprobante inválido: usa PNG, JPEG o WebP de hasta 2 MiB.") from exc
