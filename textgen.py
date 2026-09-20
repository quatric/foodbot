import random
import re

_PLACEHOLDER_RE = re.compile(r"\{(\w+)\}")


def _pick(options):
    """Pick a random option; entries may be [value, weight] pairs."""
    choices = []
    weights = []
    for opt in options:
        if isinstance(opt, list):
            value, weight = opt
        else:
            value, weight = opt, 1
        choices.append(value)
        weights.append(weight)
    return random.choices(choices, weights=weights, k=1)[0]


class TextGenerator:
    """Fills a random template with randomly-picked (optionally weighted) parts."""

    def __init__(self, templates, parts, variables=None):
        self.templates = templates
        self.parts = parts
        self.variables = variables or {}

    def generate_string(self):
        template = random.choice(self.templates)

        def replace(match):
            key = match.group(1)
            if key in self.variables:
                return str(self.variables[key])
            if key in self.parts:
                return str(_pick(self.parts[key]))
            return match.group(0)

        return _PLACEHOLDER_RE.sub(replace, template)
