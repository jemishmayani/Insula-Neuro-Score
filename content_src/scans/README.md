# ASPECTS slices

`build_aspects.py` writes `app/assets/js/aspects-data.js`, used by `app/assets/js/aspects.js`. Nothing is drawn by hand.

| Part | Source | Licence |
|---|---|---|
| Basal ganglia slice: skull, cortex, nuclei, internal capsule, ventricles | Insula illustration library, plate H01 | BodyParts3D, © The Database Center for Life Science, CC BY 4.0 |
| Middle cerebral artery territory on that slice | Library plate B04a (pattern after Tatu et al., Neurology 1998) | same |
| Level above (MNI z = 26): grey and white matter | MNI ICBM152 2009a symmetric template (nilearn package) | © 1993-2009 Louis Collins, McConnell Brain Imaging Centre, MNI, McGill University; notice kept in the data file |
| Lateral ventricles and insula at MNI levels | Desikan-Killiany labels, FreeSurfer (atlasreader package) | FreeSurfer licence |
| Middle cerebral artery territory on the upper slice | Liu CF et al., Sci Data 2023;10:74 | CC BY-SA 4.0, so the data file is CC BY-SA 4.0 |

## Region borders
- Caudate, lentiform nucleus and internal capsule are the plate's own shapes. The insula is the plate's cortex medial to the line it draws between insula and opercula.
- M1 and M2 meet at the Sylvian fissure. M2 and M3 meet at a line running outwards from the back of the insula.
- M4, M5 and M6 use the same two borders carried straight up.
- **To check by a clinician:** the M borders and how deep the M regions reach into white matter. Published ASPECTS templates differ in both.

The library and the volume file are not kept in this repository.
