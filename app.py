from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from calculator import Calculator


class CalculationRequest(BaseModel):
    operation: str
    a: float
    b: float


class CalculationResponse(BaseModel):
    result: float


app = FastAPI(
    title="Лабораторная работа №8",
    description="Мини-микросервис FastAPI, вариант 8",
)


@app.get("/health")
def health() -> dict[str, str]:
    """Повышенное №1 — health endpoint мини-микросервиса."""
    return {"status": "ok"}


@app.post("/calculate", response_model=CalculationResponse)
def calculate(data: CalculationRequest) -> CalculationResponse:
    """Повышенное №1 — endpoint калькулятора."""
    operations = {
        "add": Calculator.add,
        "subtract": Calculator.subtract,
        "multiply": Calculator.multiply,
        "divide": Calculator.divide,
    }

    operation = operations.get(data.operation)

    if operation is None:
        raise HTTPException(
            status_code=400,
            detail="Неизвестная операция",
        )

    try:
        result = operation(data.a, data.b)
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        ) from exc

    return CalculationResponse(result=result)
