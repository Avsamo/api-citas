from sqlmodel import Field,Session,SQLModel, create_engine, select
from fastapi import FastAPI, Depends, Query, HTTPException
from .db import engine, get_session, create_db_and_tables
from .modelos import (
    Paciente,
    PacienteCreate,
    PacienteRead,
    PacienteActualizar,
    Servicio,
    ServicioCreate,
    ServicioRead,
    ServicioActualizar,
    Cita,
    CitaCreate,
    CitaRead,
    CitaActualizar,
)
from typing import Annotated
from datetime import date
SessionDep = Annotated[Session, Depends(get_session)]
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])

#ESPACIO DE CREACION/ LECTURA/ CONEXION ETC DE LA BASE DE DATOS

################ PACIENTES ###############
@app.post("/pacientes/", response_model=PacienteRead)
def crear_paciente(paciente:PacienteCreate,session: SessionDep) -> Paciente:
    paciente_db = Paciente.model_validate(paciente)
    session.add(paciente_db)
    session.commit()
    session.refresh(paciente_db)
    return paciente_db

@app.get("/pacientes/", response_model=list[PacienteRead])
def leer_pacientes(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[(int, Query(le=100))] = 100,
) -> list[Paciente]:
    pacientes = session.exec(select(Paciente).offset(offset).limit(limit)).all()
    return pacientes

@app.get("/pacientes/{paciente_id}", response_model=PacienteRead)
def leer_paciente(paciente_id: int, session: SessionDep) -> Paciente:
    paciente = session.get(Paciente, paciente_id)
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return paciente

############# SERVICIOS ###############
@app.post("/servicios/", response_model=ServicioRead)
def crear_servicio(servicio:ServicioCreate,session: SessionDep) -> Servicio:
    servicio_db = Servicio.model_validate(servicio)
    session.add(servicio_db)
    session.commit()
    session.refresh(servicio_db)
    return servicio_db

@app.get("/servicios/", response_model=list[ServicioRead])
def leer_servicios(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[(int, Query(le=100))] = 100,
) -> list[Servicio]:
    servicios = session.exec(select(Servicio).offset(offset).limit(limit)).all()
    return servicios

############ Citas #############
@app.post("/citas/", response_model=CitaRead)
def crear_cita(cita: CitaCreate, session: SessionDep) -> Cita:
    if not session.get(Paciente, cita.paciente_id):
        raise HTTPException(status_code=404, detail="Paciente no encontrado")

    if cita.servicio_id is not None and not session.get(Servicio, cita.servicio_id):
        raise HTTPException(status_code=404, detail="Servicio no encontrado")

    cita_db = Cita.model_validate(cita)
    session.add(cita_db)
    session.commit()
    session.refresh(cita_db)
    return cita_db

@app.get("/citas/", response_model=list[CitaRead])
def leer_citas(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[(int, Query(le=100))] = 100,
    fecha_filtro: date | None = None,
) -> list[Cita]:
    consulta = select(Cita)
    if fecha_filtro is not None:
        consulta = consulta.where(Cita.fecha == fecha_filtro)
    citas = session.exec(consulta.offset(offset).limit(limit)).all()
    return citas
