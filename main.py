from datetime import timezone

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import uuid

resp_fails_code = 400
resp_success_code = 0

app = FastAPI()

# =======================
# 数据模型
# =======================


class Vessel(BaseModel):
    imo: Optional[int] = None
    mmsi: Optional[int] = None
    lbp: Optional[float] = None
    length: Optional[float] = None
    lengthOverall: Optional[float] = None
    draught: Optional[float] = None
    breadthMoulded: Optional[float] = None
    breadth: Optional[float] = None
    breadthExtreme: Optional[float] = None
    deadweight: Optional[float] = None
    grossTonnage: Optional[float] = None
    type: Optional[str] = None


class VoyageInfoxs(BaseModel):
    voyage_id: Optional[str] = None
    voyage_start_ts: Optional[int] = None
    speed_id: Optional[str] = None


class LegModel(BaseModel):
    leg_id: Optional[str] = None
    rank: Optional[int] = None
    etd: Optional[int] = None
    eta: Optional[int] = None
    atd: Optional[int] = None
    ata: Optional[int] = None


class FinetuneRequest(BaseModel):
    vessel: Optional[Vessel]
    legs: List[LegModel]
    voyage_info: Optional[VoyageInfoxs]


async def create_voyage_info(voyage_info: dict):
    # TODO: MySQL（async）
    print("save voyage:", voyage_info)


from datetime import datetime, tzinfo


@app.post("/api/finetune")
async def finetune_without_ais(req: FinetuneRequest):
    try:
        if req.vessel is None:
            return {"code": resp_fails_code, "msg": "vessel is None"}
        uuid_str = str(uuid.uuid4())
        legs = req.legs
        atd_list = sorted([leg.atd for leg in legs if leg.atd is not None])
        if len(atd_list) > 0:
            for ts in atd_list:
                print(
                    f"ts:{ts},format:{datetime.fromtimestamp(ts / 1000, tz=timezone.utc)}"
                )

        print(atd_list)

        return {
            "code": resp_success_code,
            "msg": "ok",
            "data": {"uuid": uuid_str, "speed_id": req.voyage_info.speed_id},
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
