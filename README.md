# DiatomMorph MCP Server

Apply diatom-inspired aesthetic patterns for fine detail and optical enhancement.

## Installation

```bash
pip install -e .
```

## Usage

```bash
python3 diatom_morph.py
```

Or import directly:

```python
from diatom_morph import enhance_diatom_aesthetic

result = enhance_diatom_aesthetic(
    "base prompt",
    shape_preference="centric",
    surface_detail="highly_detailed",
    optical_effects=True
)
```

## Tools

- **enhance_diatom_aesthetic(prompt, shape_preference, surface_detail, optical_effects)** - Apply diatom patterns
- **map_diatom_morphology(prompt, shape_preference)** - Map diatom parameters
- **get_diatom_optical_properties(shape_type, surface_detail)** - Get optical properties

## Diatom Patterns

- centric
- pennate
- radial
- areoled
- fibrous

## License

MIT
