from datetime import date, time

from sqlmodel import Field,Session,SQLModel, create_engine, select

#PACIENTE
class PacienteBase(SQLModel):
    nombre: str = Field(index=True)
    telefono: int | None = Field(default=None, index=True)
    correo: str | None = Field(default=None, index=True)   

class Paciente(PacienteBase,table=True):
    id: int | None = Field(default=None, primary_key=True)

class PacienteCreate(PacienteBase):
    pass  

class PacienteRead(PacienteBase):
    id: int

class PacienteActualizar(PacienteBase):
    nombre: str | None
    telefono: int | None
    correo: str | None
#SERVICIO
class ServicioBase(SQLModel):
    nombre: str = Field(index=True)
    duracion: int | None = Field(default=None, index=True)
    precio: int | None = Field(default=None, index=True)  

class Servicio(ServicioBase,table=True):
    id: int | None = Field(default=None, primary_key=True)

class ServicioCreate(ServicioBase):
    pass  

class ServicioRead(ServicioBase):
    id: int

class ServicioActualizar(ServicioBase):
    nombre: str | None
    duracion: int | None
    precio: int | None

#CITAS
class CitaBase(SQLModel):
    paciente_id: int = Field(default=None, index=True, foreign_key="paciente.id")
    servicio_id: int | None = Field(default=None, index=True, foreign_key="servicio.id")
    fecha: date | None = Field(default=None, index=True)  
    hora_inicio: time | None = Field(default=None)

class Cita(CitaBase,table=True):
    id: int | None = Field(default=None, primary_key=True)

class CitaCreate(CitaBase):
    pass  

class CitaRead(CitaBase):
    id: int

class CitaActualizar(CitaBase):
    paciente_id: int | None
    servicio_id: int | None
    fecha: date | None
    hora_inicio: time | None