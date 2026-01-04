"""
ComfyUI-STARFlow: Custom nodes for STARFlow text-to-image generation
Based on Apple's STARFlow model: https://github.com/apple/ml-starflow
"""

from .nodes import (
    STARFlowCheckpointLoader,
    STARFlowT5TextEncode,
    STARFlowSampler,
    STARFlowVAEDecode,
)

NODE_CLASS_MAPPINGS = {
    "STARFlowCheckpointLoader": STARFlowCheckpointLoader,
    "STARFlowT5TextEncode": STARFlowT5TextEncode,
    "STARFlowSampler": STARFlowSampler,
    "STARFlowVAEDecode": STARFlowVAEDecode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "STARFlowCheckpointLoader": "STARFlow Checkpoint Loader",
    "STARFlowT5TextEncode": "STARFlow T5 Text Encode",
    "STARFlowSampler": "STARFlow Sampler",
    "STARFlowVAEDecode": "STARFlow VAE Decode",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
