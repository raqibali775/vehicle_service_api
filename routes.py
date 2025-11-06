from fastapi import FastAPI
from database import add_service, get_all_services, update_service, delete_service

app = FastAPI()

@app.get("/")
def health_check():
    return {"status": "Vehicle Service Log is running"}


@app.post("/v1/service")
def create_services(car_model: str, services_date: str, cost: float ):
    result = add_service(car_model,   services_date, cost)
    if result:
        return {"Message": f"Service record add for {car_model} on {services_date} with cost {cost}"}

@app.get("/v1/services")
def view_services():
    records = get_all_services()
    return {"All Service Logs": records}

@app.put("/v1/service/{id}")
def update_service(id: int, car_model: str, services_date: str, cost: float):
    result = update_service(id, car_model, services_date, cost)
    if result:
        return {"Message": f"Service record with id {id} updated to {car_model} on {services_date} with cost {cost}"}
    
@app.delete("/v1/service/{id}")
def remove_service(id: int):
    result = delete_service(id)
    if result:
        return {"Message": f"Service record with ID {id} has been deleted"}
    