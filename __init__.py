# __init__.py in lapiro_nodes folder
from .lapiro_aspect_ratio import LapiroAspectRatio

# (Optionally import other nodes in this folder if you have more .py files)

NODE_CLASS_MAPPINGS = {
    "LapiroAspectRatio": LapiroAspectRatio
}

# Optionally:
NODE_DISPLAY_NAME_MAPPINGS = {
    "LapiroAspectRatio": "Lapiro Aspect Ratio"
}