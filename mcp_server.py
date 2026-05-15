# --- FASTAPI REPLACEMENT FOR MCP SERVER ---
import os
import pandas as pd
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class HRDataRequest(BaseModel):
    data: dict


@app.post("/ingest_hr_data")
async def ingest_hr_data(file: UploadFile = File(...)):
    try:
        if file.filename.endswith(".csv"):
            df = pd.read_csv(file.file)
        elif file.filename.endswith(".xlsx"):
            df = pd.read_excel(file.file)
        else:
            raise HTTPException(status_code=400, detail="Unsupported file type")
        df = df.drop_duplicates().fillna(0)
        return {"columns": list(df.columns), "rows": df.to_dict(orient="records")}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/employee_stats")
async def employee_stats(req: HRDataRequest):
    try:
        df = pd.DataFrame(req.data)
        stats = {}
        if "Department" not in df.columns:
            raise HTTPException(status_code=400, detail="Missing 'Department' column")
        for dept in df["Department"].unique():
            sub = df[df["Department"] == dept]
            stats[dept] = {
                "joinings": int(sub[sub["Status"] == "Joined"].shape[0]),
                "exits": int(sub[sub["Status"] == "Exited"].shape[0]),
                "promotions": int(sub[sub["Action"] == "Promoted"].shape[0]),
                "attrition": float(sub[sub["Status"] == "Exited"].shape[0])
                / max(sub.shape[0], 1),
                "trainings": int(sub[sub["Action"] == "Trained"].shape[0]),
            }
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run("mcp_server:app", host="0.0.0.0", port=8000, reload=True)
