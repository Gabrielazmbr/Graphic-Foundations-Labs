from .Image import Image, ImageAccessError, rgba
# __init__.py calls the file Image.py and imports its 3 classes Image, ImageAccessError, and rgba
__all__ = [Image, rgba]
# __all__ lets the user import the classes in the list when he does something like "from image import *"
# As ImageAccessError is not in the list, the user can't import it directly from the module, would have to import it explicitly
# Like this: from .Image import ImageAccessError
