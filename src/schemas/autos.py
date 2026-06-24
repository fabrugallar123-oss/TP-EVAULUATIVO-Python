from typing import Annotated

from pydantic import BaseModel, Field


class AutoBase(BaseModel):
    marca: Annotated[
        str,
        Field(min_length=2, max_length=30, description="Marca del auto")
    ]

    modelo: Annotated[
        str,
        Field(min_length=1, max_length=30, description="Modelo")
    ]

    anio: Annotated[
        int,
        Field(ge=1900, le=2100, description="Año del vehículo")
    ]

    precio: Annotated[
        float,
        Field(gt=0, description="Precio del vehículo")
    ]


class Auto(AutoBase):
    id: Annotated[
        int,
        Field(gt=0, description="Identificador del auto")
    ]