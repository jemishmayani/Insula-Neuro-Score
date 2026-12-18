"""Format example only (not built). Copy the shape, not the content."""
SPECIALTY = {"id": "neurocritical", "name": "Neuro critical care", "blurb": "ICP, cerebral physiology, brain injury, sedation, organ support and brain-stem death."}
SOURCES = {
    "ex_btf4": "Carney N, Totten AM, O'Reilly C, et al. Guidelines for the management of severe traumatic brain injury, fourth edition. Neurosurgery. 2017;80(1):6-15.",
}
TOPICS = [
    {"id": "monro-kellie", "area": "Intracranial pressure", "title": "Monro-Kellie doctrine and ICP",
     "summary": "Why pressure rises steeply once compensation is used up, and what the ICP waveform shows.",
     "keywords": ["icp", "compliance", "pressure-volume curve", "lundberg"],
     "points": [{"text": "The skull is a fixed box holding brain, blood and CSF, so a rise in one must be offset by a fall in another.", "src": ["ex_btf4"]}],
     "viva": [{"q": "What is the normal ICP in an adult lying flat?", "a": "About 5-15 mmHg. Treatment is advised above 22 mmHg in severe TBI (BTF 4th edition).", "src": ["ex_btf4"]}],
     "pitfalls": ["Calling the ICP waveform P1 the 'tidal wave': P1 is percussion, P2 tidal, P3 dicrotic."],
     "verify": ["Normal ICP range is from general teaching."],
     "related": {"scores": ["cpp"], "drugs": ["mannitol"], "protocols": ["osmotherapy"], "consent": ["evd"]}},
]
