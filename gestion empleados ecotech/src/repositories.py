from typing import List, Optional, Tuple
from datetime import date
from db import db_cursor, get_connection

class UsuarioRepo:
    @staticmethod
    def crear(username: str, password_hash: bytes, email: str, role: str='user') -> int:
        with db_cursor() as cur:
            cur.execute("""INSERT INTO usuarios(username, password_hash, email, role) VALUES(%s,%s,%s,%s)""", 
                        (username, password_hash, email, role))
            return cur.lastrowid

    @staticmethod
    def get_by_username(username: str) -> Optional[dict]:
        with db_cursor() as cur:
            cur.execute("SELECT * FROM usuarios WHERE username=%s", (username,))
            return cur.fetchone()

class DepartamentoRepo:
    @staticmethod
    def crear(nombre: str, gerente_id: Optional[int]=None) -> int:
        with db_cursor() as cur:
            cur.execute("INSERT INTO departamentos(nombre, gerente_id) VALUES(%s,%s)", (nombre, gerente_id))
            return cur.lastrowid

    @staticmethod
    def listar() -> List[dict]:
        with db_cursor() as cur:
            cur.execute("SELECT * FROM departamentos ORDER BY id DESC")
            return cur.fetchall()

    @staticmethod
    def actualizar(id_: int, nombre: str, gerente_id: Optional[int]):
        with db_cursor() as cur:
            cur.execute("UPDATE departamentos SET nombre=%s, gerente_id=%s WHERE id=%s", (nombre, gerente_id, id_))

    @staticmethod
    def eliminar(id_: int):
        with db_cursor() as cur:
            cur.execute("DELETE FROM departamentos WHERE id=%s", (id_,))

class EmpleadoRepo:
    @staticmethod
    def crear(nombre: str, fecha_inicio: date, salario: float, direccion: str, telefono: str, email: Optional[str], departamento_id: Optional[int]) -> int:
        with db_cursor() as cur:
            cur.execute("""INSERT INTO empleados(nombre, fecha_inicio, salario, direccion, telefono, email, departamento_id)
                           VALUES(%s,%s,%s,%s,%s,%s,%s)""", (nombre, fecha_inicio, salario, direccion, telefono, email, departamento_id))
            return cur.lastrowid

    @staticmethod
    def listar() -> List[dict]:
        with db_cursor() as cur:
            cur.execute("""SELECT e.*, d.nombre AS departamento
                           FROM empleados e LEFT JOIN departamentos d ON d.id=e.departamento_id
                           ORDER BY e.id DESC""")
            return cur.fetchall()

    @staticmethod
    def actualizar(id_: int, **fields):
        cols, vals = [], []
        for k,v in fields.items():
            cols.append(f"{k}=%s"); vals.append(v)
        if not cols: return
        vals.append(id_)
        with db_cursor() as cur:
            cur.execute(f"UPDATE empleados SET {', '.join(cols)} WHERE id=%s", vals)

    @staticmethod
    def eliminar(id_: int):
        with db_cursor() as cur:
            cur.execute("DELETE FROM empleados WHERE id=%s", (id_,))

class ProyectoRepo:
    @staticmethod
    def crear(nombre: str, descripcion: str, fecha_inicio: date) -> int:
        with db_cursor() as cur:
            cur.execute("INSERT INTO proyectos(nombre, descripcion, fecha_inicio) VALUES(%s,%s,%s)", (nombre, descripcion, fecha_inicio))
            return cur.lastrowid

    @staticmethod
    def listar() -> List[dict]:
        with db_cursor() as cur:
            cur.execute("SELECT * FROM proyectos ORDER BY id DESC")
            return cur.fetchall()

    @staticmethod
    def eliminar(id_: int):
        with db_cursor() as cur:
            cur.execute("DELETE FROM proyectos WHERE id=%s", (id_,))
    
    @staticmethod
    def actualizar(id_: int, campo: str, valor):
        with get_connection().cursor() as cur:
            cur.execute(f"UPDATE proyectos SET {campo}=%s WHERE id=%s", (valor, id_))
            cur.connection.commit()

class EmpleadoProyectoRepo:
    @staticmethod
    def asignar(empleado_id: int, proyecto_id: int, rol: str='Miembro'):
        with db_cursor() as cur:
            cur.execute("""INSERT INTO empleado_proyecto(empleado_id, proyecto_id, rol_en_proyecto) VALUES(%s,%s,%s)
                           ON DUPLICATE KEY UPDATE rol_en_proyecto=VALUES(rol_en_proyecto)""", (empleado_id, proyecto_id, rol))

    @staticmethod
    def desasignar(empleado_id: int, proyecto_id: int):
        with db_cursor() as cur:
            cur.execute("DELETE FROM empleado_proyecto WHERE empleado_id=%s AND proyecto_id=%s", (empleado_id, proyecto_id))

    @staticmethod
    def listar_por_proyecto(proyecto_id: int) -> List[dict]:
        with db_cursor() as cur:
            cur.execute("""SELECT ep.*, e.nombre FROM empleado_proyecto ep 
                           JOIN empleados e ON e.id=ep.empleado_id WHERE proyecto_id=%s""", (proyecto_id,))
            return cur.fetchall()

class RegistroTiempoRepo:
    @staticmethod
    def crear(empleado_id: int, proyecto_id: int, fecha: date, horas: float, descripcion: str) -> int:
        with db_cursor() as cur:
            cur.execute("""INSERT INTO registros_tiempo(empleado_id, proyecto_id, fecha, horas, descripcion)
                           VALUES(%s,%s,%s,%s,%s)""", (empleado_id, proyecto_id, fecha, horas, descripcion))
            return cur.lastrowid

    @staticmethod
    def listar() -> List[dict]:
        with db_cursor() as cur:
            cur.execute("""SELECT rt.*, e.nombre AS empleado, p.nombre AS proyecto
                           FROM registros_tiempo rt
                           JOIN empleados e ON e.id=rt.empleado_id
                           JOIN proyectos p ON p.id=rt.proyecto_id
                           ORDER BY rt.fecha DESC, rt.id DESC""" )
            return cur.fetchall()
