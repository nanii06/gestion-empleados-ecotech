from typing import Optional, List
from datetime import date
from models import Empleado, Departamento, Proyecto, RegistroTiempo, UsuarioAdmin, UsuarioHR, UsuarioComun
from repositories import (EmpleadoRepo, DepartamentoRepo, ProyectoRepo, EmpleadoProyectoRepo, RegistroTiempoRepo, UsuarioRepo)
from security import hash_password, verify_password

class AuthService:
    @staticmethod
    def registrar_usuario(username: str, password: str, email: str, role: str='user') -> int:
        pwd = hash_password(password)
        return UsuarioRepo.crear(username, pwd, email, role)

    @staticmethod
    def login(username: str, password: str):
        u = UsuarioRepo.get_by_username(username)
        if not u or not verify_password(password, u['password_hash']):
            raise PermissionError("Credenciales inválidas")
        role = u['role']
        if role == 'admin': return UsuarioAdmin(username)
        if role == 'hr': return UsuarioHR(username)
        return UsuarioComun(username)

class EmpleadoService:
    @staticmethod
    def crear(e: Empleado) -> int:
        return EmpleadoRepo.crear(e.nombre, e.fecha_inicio, e.salario, e._direccion, e._telefono, e.email, e.departamento_id)

    @staticmethod
    def listar() -> List[dict]: return EmpleadoRepo.listar()

    @staticmethod
    def actualizar(id_: int, **fields): EmpleadoRepo.actualizar(id_, **fields)

    @staticmethod
    def eliminar(id_: int): EmpleadoRepo.eliminar(id_)

class DepartamentoService:
    @staticmethod
    def crear(d: Departamento) -> int: return DepartamentoRepo.crear(d.nombre, d.gerente_id)
    @staticmethod
    def listar(): return DepartamentoRepo.listar()
    @staticmethod
    def actualizar(id_: int, nombre: str, gerente_id: Optional[int]): DepartamentoRepo.actualizar(id_, nombre, gerente_id)
    @staticmethod
    def eliminar(id_: int): DepartamentoRepo.eliminar(id_)

class ProyectoService:
    @staticmethod
    def crear(p: Proyecto) -> int:
        return ProyectoRepo.crear(p.nombre, p.descripcion, p.fecha_inicio)

    @staticmethod
    def listar() -> list[dict]:
        return ProyectoRepo.listar()

    @staticmethod
    def eliminar(id_: int):
        ProyectoRepo.eliminar(id_)

    @staticmethod
    def actualizar(id_: int, campo: str, valor):
        ProyectoRepo.actualizar(id_, campo, valor)


class AsignacionService:
    @staticmethod
    def asignar_empleado_a_proyecto(empleado_id: int, proyecto_id: int, rol: str='Miembro'):
        EmpleadoProyectoRepo.asignar(empleado_id, proyecto_id, rol)

    @staticmethod
    def desasignar_empleado_de_proyecto(empleado_id: int, proyecto_id: int):
        EmpleadoProyectoRepo.desasignar(empleado_id, proyecto_id)

class RegistroTiempoService:
    @staticmethod
    def crear(rt: RegistroTiempo) -> int:
        return RegistroTiempoRepo.crear(rt._empleado_id, rt._proyecto_id, rt._fecha, rt._horas, rt._descripcion)

    @staticmethod
    def listar(): return RegistroTiempoRepo.listar()
