import os
import pynetbox
from dotenv import load_dotenv

load_dotenv()

nb = pynetbox.api(os.getenv("NETBOX_URL"), token=os.getenv("NETBOX_TOKEN"))

site = nb.dcim.sites.get(slug="lte-demo-site") or nb.dcim.sites.create({
    "name": "LTE Demo Site",
    "slug": "lte-demo-site"
})

manufacturer = nb.dcim.manufacturers.get(slug="nokia") or nb.dcim.manufacturers.create({
    "name": "Nokia",
    "slug": "nokia"
})

role = nb.dcim.device_roles.get(slug="lte-enodeb") or nb.dcim.device_roles.create({
    "name": "LTE-eNodeB",
    "slug": "lte-enodeb",
    "color": "ff0000"
})

device_type = nb.dcim.device_types.get(slug="lte-enodeb-v1") or nb.dcim.device_types.create({
    "model": "LTE-eNodeB-v1",
    "slug": "lte-enodeb-v1",
    "manufacturer": manufacturer.id
})

devices = ["eNodeB-Delhi-01", "eNodeB-Lucknow-01", "MME-Core-01"]

for dev in devices:
    existing = nb.dcim.devices.get(name=dev)
    if existing:
        print(f"Already exists: {dev}")
    else:
        nb.dcim.devices.create({
            "name": dev,
            "device_type": device_type.id,
            "role": role.id,
            "site": site.id,
            "status": "active"
        })
        print(f"Created device: {dev}")
