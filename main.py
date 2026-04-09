import os
from auth import get_session
from payloads import make_payload
from satellites import SATELLITES
from utils import snap_bbox_to_grid

session = get_session()

tile_bbox = [35.666439, -6.23476, 35.861576, -6.075694]
dx = dy = 0.0002
origin_x, origin_y = tile_bbox[0], tile_bbox[-1]
bbox_snapped, W, H = snap_bbox_to_grid(tile_bbox, origin_x, origin_y, dx, dy)

payload = make_payload(SATELLITES["s1"], bbox_snapped, W, H, "2022-01-05T00:00:00Z", "2022-01-06T00:00:00Z")

url = "https://sh.dataspace.copernicus.eu/api/v1/process"
headers = {"Content-Type": "application/json", "Accept": "application/tar"}

resp = session.post(url, json=payload)

with open("output.tiff", "wb") as f:
    f.write(resp.content)

print("Saved output.tiff")

print("status:", resp.status_code)
print("content-type:", resp.headers.get("content-type"))