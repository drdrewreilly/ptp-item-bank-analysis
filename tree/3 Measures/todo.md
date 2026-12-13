1. Refer to the data on the Monash Drive at `/Manuscript/codebook` for slugs.
2. Refer to the documents in `/Manuscript/measures/` to match items with scales and subscales.
3. Change the headers of the measures in each spreadsheet to use the slug e.g. `Mini-IPIP 5` -> `miniipip_emstab1`.
4. Add the following metadata colums to each spreadsheet with the corresponding collection phase values:
    - `phase`: `s1`, `s2` or `s3`
    - `population`: `gp` or `sf`
    - `recruitment`: `pr` or `pc` or `lk` - note that `lk` and `pc` may be in the `source` column.
5. Separate the data for each measure into individual `<measure-slug>.csv` files. Each file contains:
    - The participant uuid.
    - The data for each item in the measure.
    - The metadata from step 4.
6. Collate the demographic data for all participants into a single `participants.csv` file with:
    - The participant uuid.
    - The demographic data for each participant.
    - The metadata from step 4.