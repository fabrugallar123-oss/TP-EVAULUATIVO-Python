from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Query

from schemas.autos import Auto, AutoBase

router = APIRouter()

# Base de Datos Simulada

autos: list[Auto] = [
    Auto(id=1, marca="Toyota", modelo="Corolla", anio=2022, precio=25000),
    Auto(id=2, marca="Ford", modelo="Focus", anio=2021, precio=22000),
    Auto(id=3, marca="Honda", modelo="Civic", anio=2023, precio=28000),
]

@router.post("/", response_model=Auto)
def crear_auto(auto: AutoBase):

    nuevo = Auto(
        id=len(autos) + 1,
        **auto.model_dump()
    )

    autos.append(nuevo)

    return nuevo

@router.get("/", response_model=list[Auto])
def obtener_autos():

    return autos

@router.get(
    "/{id_auto}",
    response_model=Auto,
    responses={
        404: {"descripcion": "Auto no encontrado"}
    }
)
def obtener_auto(
    id_auto: Annotated[
        int,
        Path(gt=0, descripcion="ID del auto")
    ]
):

    for auto in autos:
        if auto.id == id_auto:
            return auto

    raise HTTPException(
        status_code=404,
        detalle="Auto no encontrado"
    )

@router.put(
    "/{id_auto}",
    response_model=Auto,
    responses={
        404: {"descripcion": "Auto no encontrado"}
    }
)
def editar_auto(
    id_auto: Annotated[
        int,
        Path(gt=0)
    ],
    auto_actualizado: AutoBase
):

    for i, auto in enumerate(autos):

        if auto.id == id_auto:

            autos[i] = Auto(
                id=id_auto,
                **auto_actualizado.model_dump()
            )

            return autos[i]

    raise HTTPException(
        status_code=404,
        detalle="Auto no encontrado"
    )

@router.delete(
    "/{id_auto}",
    response_model=Auto,
    responses={
        404: {"descripcion": "Auto no encontrado"}
    }
)
def eliminar_auto(
    id_auto: Annotated[
        int,
        Path(gt=0)
    ]
):

    for auto in autos:

        if auto.id == id_auto:

            autos.remove(auto)

            return auto

    raise HTTPException(
        status_code=404,
        detalle="Auto no encontrado"
    )