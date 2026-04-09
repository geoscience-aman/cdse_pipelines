from utils import load_evalscript

def make_payload(sat_config, bbox, width, height, time_from, time_to):
    """
    Create a Sentinel Hub payload for a given satellite config and snapped bbox.

    bbox: already snapped [minx, miny, maxx, maxy]
    width, height: output dimensions corresponding to the snapped bbox
    """
    responses = [{"identifier": b, "format": {"type": "image/tiff"}} for b in sat_config["bands"]]

    payload = {
        "input": {
            "bounds": {
                "bbox": bbox,
                "properties": {"crs": "https://www.opengis.net/def/crs/EPSG/0/4326"}
            },
            "data": [{
                "type": sat_config["type"],
                "dataFilter": {
                    "timeRange": {"from": time_from, "to": time_to},
                    "acquisitionMode": sat_config.get("acquisitionMode"),
                    "polarization": sat_config.get("polarization"),
                    "resolution": sat_config.get("resolution")
                },
                "processing": sat_config.get("processing")
            }]
        },
        "output": {
            "width": width,
            "height": height,
            "cogOutput": True,
            "responses": responses
        },
        "evalscript": load_evalscript(sat_config["evalscript_file"])
    }

    return payload