from datetime import date
from abc import ABC, abstractmethod
from typing import Optional
from validators import not_empty, valid_email, positive_money, positive_hours, valid_date

class Persona(ABC):
    def __init__(self, nombre: str, email: Optional[str] = None):
        self._nombre = not_empty(nombre, 'nombre')
        self._email = valid_email(email) if email else None

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        self._nombre = not_empty(value, 'nombre')

    @property
    def email(self) -> Optional[str]:
        return self._email

    @email.setter
    def email(self, value: Optional[str]):
        self._email = valid_email(value) if value else None

class Empleado(Persona):
    def __init__(self, nombre: str, fecha_inicio: date, salario: float, direccion: str = '', telefono: str = '', email: Optional[str]=None, departamento_id: Optional[int]=None, id: Optional[int]=None):
        super().__init__(nombre, email)
        self._id = id
        self._fecha_inicio = valid_date(fecha_inicio)
        self._salario = positive_money(salario)
        self._direccion = direccion
        self._telefono = telefono
        self._departamento_id = departamento_id

    @property
    def id(self): return self._id

    @property
    def fecha_inicio(self): return self._fecha_inicio

    @property
    def salario(self): return self._salario

    @salario.setter
    def salario(self, value: float): self._salario = positive_money(value)

    @property
    def departamento_id(self): return self._departamento_id

    @departamento_id.setter
    def departamento_id(self, value: Optional[int]): self._departamento_id = value

class UsuarioBase(ABC):
    def __init__(self, username: str):
        self._username = not_empty(username, 'username')

    @property
    def username(self): return self._username

    @abstractmethod
    def puede(self, accion: str) -> bool: ...

class UsuarioAdmin(UsuarioBase):
    def puede(self, accion: str) -> bool: return True

class UsuarioHR(UsuarioBase):
    def puede(self, accion: str) -> bool:
        return accion in {'ver', 'crear', 'actualizar', 'eliminar', 'asignar', 'reportes'}

class UsuarioComun(UsuarioBase):
    def puede(self, accion: str) -> bool:
        return accion in {'ver', 'reportes'}

class Departamento:
    def __init__(self, nombre: str, gerente_id: Optional[int]=None, id: Optional[int]=None):
        self._id = id
        self._nombre = not_empty(nombre, 'nombre')
        self._gerente_id = gerente_id

    @property
    def id(self): return self._id

    @property
    def nombre(self): return self._nombre

    @nombre.setter
    def nombre(self, value: str): self._nombre = not_empty(value, 'nombre')

    @property
    def gerente_id(self): return self._gerente_id

    @gerente_id.setter
    def gerente_id(self, value: Optional[int]): self._gerente_id = value

class Proyecto:
    def __init__(self, nombre: str, descripcion: str, fecha_inicio: date, id: Optional[int]=None):
        self._id = id
        self._nombre = not_empty(nombre, 'nombre')
        self._descripcion = descripcion or ''
        self._fecha_inicio = valid_date(fecha_inicio)

    @property
    def id(self): return self._id

class RegistroTiempo:
    def __init__(self, empleado_id: int, proyecto_id: int, fecha: date, horas: float, descripcion: str = '', id: Optional[int]=None):
        self._id = id
        self._empleado_id = int(empleado_id)
        self._proyecto_id = int(proyecto_id)
        self._fecha = valid_date(fecha)
        self._horas = positive_hours(horas)
        self._descripcion = descripcion or ''

    @property
    def id(self): return self._id
