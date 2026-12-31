from gi.repository import Gimp

# def get_layer(image, layer_name, required=True) -> Gimp.Layer:
#     """
#     Gets the expected layer or throws an exception. Use this for situations
#     where the layer's presence is required

#     TODO pull into layerManager
#     """
#     layer = image.get_layer_by_name(layer_name)
#     if layer is None and required:
#         message = f'Missing required layer {layer_name}'
#         Gimp.message(message)
#         raise ConfigurationException(message)
#     return layer

class LayerManager:
    """
    simple abstraction layer for pulling layers from the image
    """
    def __init__(self, image):
        self.image = image

    def layer(self, layer_name:str, required=True) -> Gimp.Layer:
        """
        Gets the expected layer. Throws an exception if it's required and not found
        """
        layer = self.image.get_layer_by_name(layer_name)
        if layer is None and required:
            message = f'Missing required layer {layer_name}'
            Gimp.message(message)
            raise ConfigurationException(message)
        return layer

    def set_layer_visible_by_name(self, layer_name: str, visible: bool, required=True):
        """
        helper method for setting visibility for layers by name
        (if you have the layer object, just use `layer.set_visible()`)
        """
        if layer := self.layer(layer_name=layer_name, required=required):
            layer.set_visible(visible)

    def layers_with_prefix(self, prefix: str, parent=None, required=False) -> list[Gimp.Layer]:
        """
        Gets all layers (including nested ones) whose name starts with prefix,
        in top-to-bottom order. Throws if required and none are found
        """
        matches = []
        if parent:
            stack = list(reversed(self.layer(parent).get_children()))
        else:
            stack = list(reversed(self.image.get_layers()))

        while stack:
            layer = stack.pop()
            if layer.get_name().startswith(prefix):
                matches.append(layer)
            if layer.is_group():
                stack.extend(reversed(layer.get_children()))

        if not matches and required:
            message = f'Missing required layers with prefix {prefix}'
            Gimp.message(message)
            raise ConfigurationException(message)
        return matches

    

class ConfigurationException(Exception):
    pass