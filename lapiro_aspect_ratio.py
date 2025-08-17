import torch

class LapiroAspectRatio:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(cls):
        aspect_ratios = [
            "custom",
            # civit.ai presets (13:19 aspect ratio)
            "13:19 civit 666x973",
            "13:19 civit 832x1216",
            "13:19 civit 998x1459",
            # 2:3 Portrait variants
            "2:3 portrait small 640x960",
            "2:3 portrait medium 832x1216",
            "2:3 portrait large 960x1440",
            # 16:9 Landscape presets
            "16:9 landscape extra small 640x360",
            "16:9 landscape tiny 960x540",
            "16:9 landscape small 1280x720",
            "16:9 landscape medium 1344x768",
            "16:9 landscape large 2560x1440",
            # Ultra presets (3440x1440) with lower increments
            "ultra native 3440x1440",
            "ultra medium 2880x1212",
            "ultra low 2560x1080",
            "ultra lower 2408x1008",
            "ultra very low 2064x864",
        ]
        return {
            "required": {
                "aspect_ratio": (aspect_ratios,),
                "width": ("INT", {"default": 1024, "min": 64, "max": 8192}),
                "height": ("INT", {"default": 1024, "min": 64, "max": 8192}),
                "swap_dimensions": (["Off", "On"],),
            }
        }

    # The node will output just two integers: width and height
    RETURN_TYPES = ("INT", "INT", )
    RETURN_NAMES = ("width", "height", )

    # This must match the method name below
    FUNCTION = "execute"

    # Change this if you want it to appear in a different category
    CATEGORY = "Lapiro"

    def execute(self, width, height, aspect_ratio, swap_dimensions):
        """
        If 'custom' is selected, we just use the user-specified width/height.
        Otherwise, we override them with a preset. Then we apply swap_dimensions if set.
        """
        if aspect_ratio != "custom":
            # 13:19
            if aspect_ratio == "13:19 civit 666x973":
                width, height = 666, 973
            elif aspect_ratio == "13:19 civit 832x1216":
                width, height = 832, 1216
            elif aspect_ratio == "13:19 civit 998x1459":
                width, height = 998, 1459

            # 2:3
            elif aspect_ratio == "2:3 portrait small 640x960":
                width, height = 640, 960
            elif aspect_ratio == "2:3 portrait medium 832x1216":
                width, height = 832, 1216
            elif aspect_ratio == "2:3 portrait large 960x1440":
                width, height = 960, 1440

            # 16:9
            elif aspect_ratio == "16:9 landscape extra small 640x360":
                width, height = 640, 360
            elif aspect_ratio == "16:9 landscape tiny 960x540":
                width, height = 960, 540
            elif aspect_ratio == "16:9 landscape small 1280x720":
                width, height = 1280, 720
            elif aspect_ratio == "16:9 landscape medium 1344x768":
                width, height = 1344, 768
            elif aspect_ratio == "16:9 landscape large 2560x1440":
                width, height = 2560, 1440

            # Ultra
            elif aspect_ratio == "ultra native 3440x1440":
                width, height = 3440, 1440
            elif aspect_ratio == "ultra medium 2880x1212":
                width, height = 2880, 1212
            elif aspect_ratio == "ultra low 2560x1080":
                width, height = 2560, 1080
            elif aspect_ratio == "ultra lower 2408x1008":
                width, height = 2408, 1008
            elif aspect_ratio == "ultra very low 2064x864":
                width, height = 2064, 864

        if swap_dimensions == "On":
            width, height = height, width

        return (width, height)
