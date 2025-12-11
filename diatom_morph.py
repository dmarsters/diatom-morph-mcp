#!/usr/bin/env python3
"""
DiatomMorph MCP Server (FastMCP Format)
Apply diatom aesthetic patterns for final layer enhancement.

Uses FastMCP decorators for clean, Anthropic-standard MCP implementation.
"""

import json
import random
from fastmcp import FastMCP

# ============================================================================
# DIATOM MORPHOLOGY TAXONOMY
# ============================================================================

DIATOM_PATTERNS = {
    "centric": {
        "keywords": ["radial", "center", "circular", "round", "symmetry"],
        "description": "Radially symmetric patterns emanating from center",
        "surface_structures": [
            "radial symmetry", "silica lattice structure", "concentric circles",
            "radial ribs", "central areola", "spoke-like patterns"
        ],
        "optical_effects": ["iridescent", "refractive", "prismatic"],
        "optical_properties": ["high_refraction", "color_dispersion", "light_play"]
    },
    
    "pennate": {
        "keywords": ["bilateral", "linear", "line", "stripe", "bilateral"],
        "description": "Bilateral symmetric patterns with linear structure",
        "surface_structures": [
            "bilateral symmetry", "linear ribbing", "raphe system",
            "axial field", "transverse striae", "valve structure"
        ],
        "optical_effects": ["directional", "linear_reflection", "streaming"],
        "optical_properties": ["anisotropic", "directional_light", "linear_refraction"]
    },
    
    "radial": {
        "keywords": ["rays", "radiation", "spreading", "expansion", "rays"],
        "description": "Radiating patterns with emphasized directional flow",
        "surface_structures": [
            "ray-like structures", "radiating ribs", "expansion patterns",
            "directional flow", "cascade formations", "spreading geometry"
        ],
        "optical_effects": ["flowing", "cascading", "radiating"],
        "optical_properties": ["flowing_refraction", "cascade_light", "spreading_color"]
    },
    
    "areoled": {
        "keywords": ["areola", "pore", "punctate", "dotted", "structured"],
        "description": "Fine pit or pore structures creating texture",
        "surface_structures": [
            "areolar patterns", "pore structures", "punctate texture",
            "regular pitting", "honeycomb patterns", "geometric gridding"
        ],
        "optical_effects": ["textured", "micro_refraction", "diffused"],
        "optical_properties": ["micro_texture", "diffuse_reflection", "soft_focus"]
    },
    
    "fibrous": {
        "keywords": ["fiber", "filament", "thread", "strands", "fibrous"],
        "description": "Fine fiber or filament-like surface structures",
        "surface_structures": [
            "fibrous texture", "filament patterns", "thread-like ribs",
            "strand formations", "twisted patterns", "helical structures"
        ],
        "optical_effects": ["fibrous_texture", "twisted_light", "thread_like"],
        "optical_properties": ["anisotropic_texture", "fiber_direction", "twisted_refraction"]
    }
}

# ============================================================================
# MCP SERVER SETUP
# ============================================================================

mcp = FastMCP("diatom-morph")

# ============================================================================
# TOOL IMPLEMENTATIONS
# ============================================================================

@mcp.tool()
def enhance_diatom_aesthetic(
    prompt: str,
    shape_preference: str = "centric",
    surface_detail: str = "moderate",
    optical_effects: bool = True
) -> str:
    """
    Apply diatom-inspired aesthetic patterns to a prompt.
    
    Augments a prompt with microscopic diatom structure patterns,
    creating fine-detailed surface and optical enhancement.
    
    Args:
        prompt: Base prompt or previous layer output
        shape_preference: Diatom pattern type (centric, pennate, radial, etc.)
        surface_detail: Level of surface detail (minimal, moderate, highly_detailed)
        optical_effects: Include optical effect descriptions
    
    Returns:
        Enhanced prompt with diatom aesthetic patterns
    """
    
    if shape_preference not in DIATOM_PATTERNS:
        shape_preference = "centric"
    
    pattern = DIATOM_PATTERNS[shape_preference]
    
    # Select surface structures based on detail level
    detail_map = {
        "minimal": 1,
        "moderate": 2,
        "highly_detailed": 3
    }
    num_structures = detail_map.get(surface_detail, 2)
    
    selected_structures = random.sample(
        pattern["surface_structures"],
        min(num_structures, len(pattern["surface_structures"]))
    )
    
    enhancement = f"Applied {shape_preference} diatom patterns - Adding: {', '.join(selected_structures)}"
    
    if optical_effects:
        selected_optical = random.sample(pattern["optical_effects"], min(2, len(pattern["optical_effects"])))
        enhancement += f", optical effects: {', '.join(selected_optical)}"
    
    return f"{prompt}\n{enhancement}"


@mcp.tool()
def map_diatom_morphology(
    prompt: str,
    shape_preference: str = "auto"
) -> dict:
    """
    Map diatom morphological parameters from prompt.
    
    Analyzes a prompt and returns detailed diatom structure parameters
    suitable for visualization and aesthetic transformation.
    
    Args:
        prompt: Text to analyze
        shape_preference: Preferred diatom shape (or "auto" to detect)
    
    Returns:
        Dictionary with diatom morphological parameters
    """
    
    if shape_preference == "auto":
        prompt_lower = prompt.lower()
        scores = {
            pattern_type: sum(1 for kw in data["keywords"] if kw in prompt_lower)
            for pattern_type, data in DIATOM_PATTERNS.items()
        }
        shape_preference = max(scores, key=scores.get) if any(scores.values()) else "centric"
    
    if shape_preference not in DIATOM_PATTERNS:
        shape_preference = "centric"
    
    pattern = DIATOM_PATTERNS[shape_preference]
    
    return {
        "shape_type": shape_preference,
        "description": pattern["description"],
        "surface_structures": pattern["surface_structures"],
        "optical_effects": pattern["optical_effects"],
        "optical_properties": pattern["optical_properties"],
        "symmetry": "radial" if shape_preference == "centric" else "bilateral" if shape_preference == "pennate" else "mixed"
    }


@mcp.tool()
def get_diatom_optical_properties(
    shape_type: str,
    surface_detail: str = "moderate"
) -> dict:
    """
    Get detailed optical properties for a diatom pattern.
    
    Returns specific light interaction, refraction, and color properties
    that result from the diatom surface structure.
    
    Args:
        shape_type: Type of diatom pattern
        surface_detail: Level of surface detail
    
    Returns:
        Comprehensive optical property dictionary
    """
    
    if shape_type not in DIATOM_PATTERNS:
        shape_type = "centric"
    
    pattern = DIATOM_PATTERNS[shape_type]
    
    return {
        "shape_type": shape_type,
        "optical_properties": pattern["optical_properties"],
        "optical_effects": pattern["optical_effects"],
        "surface_structures": pattern["surface_structures"],
        "refraction_type": "prismatic" if "prismatic" in pattern["optical_effects"] else "directional" if "directional" in pattern["optical_effects"] else "diffuse",
        "color_properties": ["iridescent", "color_shifting"] if "iridescent" in pattern["optical_effects"] else ["neutral"],
        "light_interaction": "high_refraction" if "high" in str(pattern["optical_properties"]) else "moderate"
    }


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    mcp.run()
