# Recovered map review

Use the [labeling guide](VECTORIZATION_AND_LABELING_GUIDE.md) for file names and geometry types. Check the participant and map number against the [sorted source photos](https://drive.google.com/drive/folders/1hVwSL_1VE1qmoK5LewduHCWsaWftYEpG) before tracing. Save one GeoJSON per map in the participant folder beside `images/`.

## New GeoJSON files

| Participant | Map 2 | Map 3 |
| --- | --- | --- |
| Sighted P2 | [Photo](sighted_participants/p2/images/sighted_p2_map_2_image_01.jpg) | [Photo](sighted_participants/p2/images/sighted_p2_map_3_image_01.jpg) |
| Sighted P3 | [Photo](sighted_participants/p3/images/sighted_p3_map_2_image_01.jpg) | [Photo](sighted_participants/p3/images/sighted_p3_map_3_image_01.jpg) |
| Sighted P4 | [Photo](sighted_participants/p4/images/sighted_p4_map_2_image_01.jpg) | [Photo](sighted_participants/p4/images/sighted_p4_map_3_image_01.jpg) |
| Sighted P5 | Existing file, review below | [Photo](sighted_participants/p5/images/sighted_p5_map_3_image_01.jpg) |
| Blind P11 | [Photo](blind_participants/p11/images/blind_p11_map_2_image_01.jpg) | — |
| Blind P3 | — | [Source photo](https://drive.google.com/file/d/1zZHiBXjyycsA8BexbUmVSGV-pCPLr3UM/view) |

## Replacements

- [ ] [Sighted P9 Map 3](sighted_participants/p9/images/sighted_p9_map_3_image_01.jpg) duplicates Sighted P7 Map 3.
- [ ] [Blind P8 Map 3](blind_participants/p8/images/blind_p8_map_3_image_01.jpg) was traced from another participant's photo.

## Recording evidence

| Sighted participant | Time | Observation |
| --- | --- | --- |
| [P7, Map 2](https://drive.google.com/file/d/1SQQBfQTCfZyGxv9FRB4pcsWt_P180LtW/view) | 00:04–00:49 | The facilitator restores the audio map. Spoken coordinates and room names follow. Map 2 is Audio, leaving Map 3 as Visual. Only the map assignments changed for P7. |
| [P1, Maps 2 and 3](https://drive.google.com/file/d/1JN4ocgNscT3MmwSQALKQXnvBIHStKw9l/view) | 27:40–27:55, 35:00, 37:50 | Spoken Storage Room labels, the layout and the Ice Machine identification establish Map 2 as Audio first. |
| P1 | 38:38–39:45 | Audio workload in workbook order is 7, 1, 4, 10, 7, 6. The participant revises mental demand to 7. |
| P1 | 39:46–40:06, 49:00 | The facilitator requests visual reproduction. The second drawing is Map 3. |
| P1 | 50:34–51:20 | Visual mental, physical and temporal demands are 5, 1 and 3. Speech overlaps during Performance. Effort is described qualitatively. The 4 follows the frustration prompt. Leave G3, H3 and the resulting TLX score unresolved. |

## Photo review and scoring

- Map 2 Ice Machine has one named line in the reference. Each reviewed photo shows a single marker at the path. Removed one additional unlabeled point for Blind P2 and one additional unlabeled polygon per Sighted P10–P13. Retained the named lines. Sighted P12's Map 2 image is filed under Map 3, so confirm attribution with the recordings.
- Blind P2 changed from 95.42% to 97.21%. Sighted P10–P13 changed from 98.21% to 100% each. The other 20 previously scored submissions were unchanged. Both P12 scores now equal 100%, so scores alone cannot resolve condition order.
- Sighted P1 Maps 2 and 3 and Sighted P5 Map 2 match baseline geometry exactly. P5's photo shows the right marker on the vertical path with a segment extending past it. Check its position against the grid before accepting 100%. P1 now enters scoring, but both scores remain provisional.
- Blind P12 Map 3 is filed as Blind_p10 in the P12 folder. Its photo shows two rooms to the right of the long left room. The GeoJSON lacks Shoe Storage and Lunch Room. Confirm identity and redraw before renaming.
- Sighted P7 Map 3 shows two markers along the upper edge and one at lower left. Sighted P9 shows two interior markers instead. Their identical files cannot represent both photos. Check P7's upper markers and right room against image 02.
- Blind P9 Map 2 has an unnamed polygon. The separate Map 3 file has invalid geometry and Map 2 labels. Keep these separate from the Ice Machine corrections.

## Before publishing scores

- [ ] Verify Blind P7 Map 2 against a correctly attributed photo. The local image is disputed.
- [ ] Complete the remaining photo comparisons from Task 3 of the report.
- [ ] Confirm Sighted P12 using IMG_2468 and IMG_2470. Verify Sighted P2–P5 order against the report and reconcile the old exclusion flags for P3–P5 with their reinstatement.
- [ ] Check P1 visual Performance and Effort against the original response form if available.
- [ ] Run the audit, tests and scorer after vectorization. Reconcile missing assignments with study exclusions before publishing. Blind P4 and P5 are marked excluded in the current workbook.
