import os
import cloudinary
import cloudinary.uploader
import cloudinary.utils
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible


@deconstructible
class CloudinaryStorage(Storage):
    """Django 6 uyumlu resmi Cloudinary SDK tabanlı medya depolama sınıfı."""

    def _save(self, name, content):
        cloudinary.config(secure=True)
        folder = os.path.dirname(name).strip('/')
        base_name = os.path.splitext(os.path.basename(name))[0]
        options = {
            'resource_type': 'image',
            'use_filename': True,
            'unique_filename': True,
            'overwrite': False,
            'folder': f"mavi_yapi/{folder}" if folder else "mavi_yapi",
        }
        if base_name:
            options['public_id'] = base_name

        content.seek(0)
        result = cloudinary.uploader.upload(content, **options)
        return result['secure_url']

    def url(self, name):
        if name and (name.startswith('http://') or name.startswith('https://')):
            return name
        url, _ = cloudinary.utils.cloudinary_url(name, secure=True)
        return url

    def exists(self, name):
        return False

    def delete(self, name):
        pass
