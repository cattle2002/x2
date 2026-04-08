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


class SpeedInfoModel(BaseModel):
    speed_id: Optional[str] = None 
    cwd_switch: Optional[bool] = None
    cwe_switch: Optional[bool] = None
    cct_switch: Optional[bool] = None


class FinetuneRequest(BaseModel):
    vessel: Optional[Vessel] = None
    legs: List[LegModel]
    voyage_info: Optional[VoyageInfoxs] = None
    speed_info: Optional[SpeedInfoModel] = None
    callback_url: Optional[str] = None
     



async def create_voyage_info(voyage_info: dict):
    # TODO: MySQL（async）
    print("save voyage:", voyage_info)


from datetime import datetime, tzinfo
from main import Vessel

def validate_parse_req(req: FinetuneRequest):
    if req.vessel is None:
        raise ValueError("vessel is None")
    if req.legs is None :
        raise ValueError("legs is None")
    if req.voyage_info is None:
        raise ValueError("voyage_info is None")
    # legs = req.legs 
    # atd_list = sorted([leg.atd for leg in legs if leg.atd is not None]) 
    return req.vessel,req.legs,req.voyage_info, req.speed_info,req.callback_url 

@app.post("/api/finetune")
async def finetune_without_ais(req: FinetuneRequest):
    try:
        print(f'req:{req}') 
        uuid_str = str(uuid.uuid4())
        vessel,legs, voyage_info,speed_info,callback_url = validate_parse_req(req)
        atd_list = sorted([leg.atd for leg in legs if leg.atd is not None])
        if len(atd_list) > 0:
            for ts in atd_list:
                print(f"ts:{ts},format:{datetime.fromtimestamp(ts / 1000, tz=timezone.utc)}")
        
        return {
            "code": resp_success_code,
            "msg": "ok",
            "data": {"uuid": uuid_str, "speed_id": req.voyage_info.speed_id},
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
