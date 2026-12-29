# -*- coding: utf-8 -*-
"""How often a complication happens, from a named study of that operation.

A label (c, u or r) is shown on a consent page only when it is listed here. The labels that came from the
reference hospital form were removed in v0.42.0: the form is a general one, and several of its labels were far
too low for the operation (it called death rare before an emergency craniotomy).

FIGURES = {procedure: dict(bands={term: band}, notes=[(sentence for the doctor, source name, url)])}
"""

FIGURES = {
    "craniotomy-haematoma": dict(
        bands={"death": "c"},
        notes=[("Do not describe death as rare before this operation. In one study of patients aged 60 and over who had surgery for an acute subdural haematoma, about 40 in 100 died before discharge. "
                "The risk is lower in a young patient with an extradural haematoma who is still conscious.",
                "Acute subdural haematoma in older adults, BMJ Open 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8647543")]),
    "burr-hole-sdh": dict(
        bands={"recollection": "c", "death": "u"},
        notes=[("In a multicentre cohort from the United Kingdom, the haematoma came back in about 9 in 100 patients and about 2 in 100 died.",
                "United Kingdom chronic subdural haematoma cohort", "https://research.birmingham.ac.uk/en/publications/the-management-and-outcome-for-patients-with-chronic-subdural-hem/")]),
    "vp-shunt": dict(
        bands={"shunt_malfunction": "c"},
        notes=[("In the BASICS trial of first shunts in adults and children, about 25 in 100 patients needed the shunt revised. Shunts in young children fail more often.",
                "BASICS trial of shunt catheters, Lancet 2019", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7184313")]),
    "etv": dict(
        bands={"etv_failure": "c"},
        notes=[("In one adult series, the new opening failed in about 13 in 100 patients after a first operation, and in about 35 in 100 who had already had a shunt.",
                "Third ventriculostomy in adults, BMJ Open 2022", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8808390")]),
}
