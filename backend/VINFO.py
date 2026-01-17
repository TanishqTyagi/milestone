import json
from typing import Any, Dict, Optional

import httpx
from vininfo import Vin

VPIC_BASE = "https://vpic.nhtsa.dot.gov/api"
USER_AGENT = "MilestoneVINDecoder/0.1 (student project)"


def vinfo_local(vin_number: str) -> Dict[str, Any]:
    vin = Vin(vin_number)

    fields = [
        "country", "manufacturer", "region",
        "wmi", "vds", "vis",
        "year", "make", "model", "trim",
        "plant", "serial",
        "vehicle_type", "body_class",
        "engine", "fuel_type", "cylinders", "displacement",
        "valid", "check_digit",
    ]

    data: Dict[str, Any] = {"vin": vin_number}
    for f in fields:
        data[f] = getattr(vin, f, None)

    return data


async def vinfo_vpic(vin_number: str, model_year: Optional[int] = None) -> Dict[str, Any]:
    # Docs: NHTSA vPIC API. :contentReference[oaicite:2]{index=2}
    params = {"format": "json"}
    if model_year:
        params["modelyear"] = str(model_year)

    url = f"{VPIC_BASE}/vehicles/DecodeVinValuesExtended/{vin_number}"
    async with httpx.AsyncClient(headers={"User-Agent": USER_AGENT}, timeout=20.0) as client:
        r = await client.get(url, params=params)
        r.raise_for_status()
        payload = r.json()

    results = payload.get("Results") or []
    if not results:
        return {}

    row = results[0]  # flat dict
    return {
        "year": row.get("ModelYear") or None,
        "make": row.get("Make") or None,
        "model": row.get("Model") or None,
        "manufacturer": row.get("Manufacturer") or None,
        "vehicle_type": row.get("VehicleType") or None,
        "body_class": row.get("BodyClass") or None,
        "trim": row.get("Trim") or None,
        "plant": row.get("PlantCompanyName") or row.get("PlantCity") or None,
        "engine": row.get("EngineModel") or row.get("EngineConfiguration") or None,
        "fuel_type": row.get("FuelTypePrimary") or None,
        "cylinders": row.get("EngineCylinders") or None,
        "displacement": row.get("DisplacementL") or None,
    }


async def vinfo(vin_number: str) -> Dict[str, Any]:
    data = vinfo_local(vin_number)

    needs_vpic = not data.get("year") or not data.get("make") or not data.get("model")

    if needs_vpic:
        vpic = await vinfo_vpic(vin_number)
        for k, v in vpic.items():
            if data.get(k) in (None, "", "UnsupportedBrand") and v not in (None, ""):
                data[k] = v

        for k, v in vpic.items():
            if data.get(k) is None and v not in (None, ""):
                data[k] = v

    return data
