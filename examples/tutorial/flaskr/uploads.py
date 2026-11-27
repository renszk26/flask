import os
import uuid

from flask import current_app
from PIL import Image, UnidentifiedImageError
from werkzeug.utils import secure_filename


def save_image(file):
    if not file or not file.filename:
        return None
    name = secure_filename(file.filename)
    extension = name.rsplit(".", 1)[-1].lower() if "." in name else ""
    formats = {"jpg": "JPEG", "jpeg": "JPEG", "png": "PNG", "gif": "GIF", "webp": "WEBP"}
    if extension not in formats:
        raise ValueError("Envie uma imagem JPG, PNG, GIF ou WebP válida.")
    try:
        with Image.open(file.stream) as image:
            if image.format != formats[extension]:
                raise ValueError("O conteúdo não corresponde à extensão da imagem.")
            image.verify()
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise ValueError("Envie uma imagem válida.") from None
    file.stream.seek(0)
    os.makedirs(current_app.config["UPLOAD_FOLDER"], exist_ok=True)
    filename = f"{uuid.uuid4().hex}.{extension}"
    file.save(os.path.join(current_app.config["UPLOAD_FOLDER"], filename))
    return filename
