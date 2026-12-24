import re
from datetime import datetime
import posixpath
from django.utils.deconstruct import deconstructible

@deconstructible
class UploadTo:
    def __init__(self,dirname) :
        self.dirname = dirname

    def __call__(self, instance, filename):
        name, ext = posixpath.splitext(filename)

        cleaned = re.sub(r'[^\w\s-]', '', name, flags=re.UNICODE).strip().lower()
        name = re.sub(r'[-\s]+', '-', cleaned) or 'file'
        

        return posixpath.join(self.dirname, f'{name}_{datetime.now().strftime("%Y%m%d_%H%M%S")}{ext.lower()}')