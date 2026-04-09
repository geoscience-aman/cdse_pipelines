# CDSE Pipelines

Simple Copernicus Data Space Ecosystem ([CDSE]((https://dataspace.copernicus.eu/))) pipeline with reusable auth and payloads.

## Setup
Configure the bounding box and start and end time in `main.py`.

Then create and activate the conda environment with the required packages.
```bash
conda env create -f environment.yml
conda activate cdse-pipelines
```

## Run
```bash
python3 main.py
```
