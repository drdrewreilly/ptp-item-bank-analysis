1. Refer to the data on the Monash Drive at `/Manuscript/codebook` for slugs.
2. Refer to the documents in `/Manuscript/Documents/measures/` to match items with scales and subscales.
3. Change the headers of the measures in each spreadsheet to use the slug e.g. `Mini-IPIP 5` -> `miniipip_emstab1`.
4. Add the following metadata colums to each spreadsheet with the corresponding collection phase values:
    - `phase`: `s1`, `s2` or `s3`
    - `population`: `gp` or `sf`
    - `recruitment`: `pr` or `pc` or `lk` - note that `lk` and `pc` may be in the `source` column.
5. Separate the data for each measure into individual `<measure>.csv` files. Each file contains:
    - The participant uuid.
    - The data for each item in the measure.
    - The metadata from step 4.
6. Store each measure in a folder with the name of the measure. Collate and store the metadata for each measure in a `metadata.json` file in measure folder, along with the corresponding `<measure>.csv` file.
7. Reverse-score the measures.
8. For each `<measure>.csv` file, perform a missing values analysis with the expectation that each scale will have <5% of data missing. Report the percentage of missing data and use mean substitution for missing values.
9. Collate the demographic data for all participants into a single `participants.csv` file with:
    - The participant uuid.
    - The demographic data for each participant.
    - The metadata from step 4. 