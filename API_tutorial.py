# import requests
# response = requests.get("https://unstats.un.org/SDGAPI/v1/sdg/Goal/List")

# print(response.status_code)


from fastapi import FastAPI
app = FastAPI()


from functions import country_trendline, process_sdg_data, fit_trendline


@app.get("/country_trendline/{country}")
def calculate_country_trendline(country: str):
    slope, r_squared = country_trendline(country)
    return {"slope": slope, "r_squared": r_squared}

from pydantic import BaseModel
from typing import List
class TrendlineInput(BaseModel):
    timestamps: List[int]
    data: List[float]


@app.post("/fit_trendline/",
         summary="Fit a trendline to any data",
         description="Provide a list of integer timestamps and a list of floats")

def calculate_trendline(trendline_input: TrendlineInput):
    slope, r_squared = fit_trendline(trendline_input.timestamps,
                                     trendline_input.data)
    return {"slope": slope, "r_squared": r_squared}