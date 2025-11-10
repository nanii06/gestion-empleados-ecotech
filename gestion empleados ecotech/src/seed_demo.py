from datetime import date
from services import DepartamentoService, ProyectoService, EmpleadoService, RegistroTiempoService, AsignacionService, AuthService
from models import Empleado, Departamento, Proyecto, RegistroTiempo
from pymysql.err import IntegrityError

def main():
    # Usuarios demo
    try:
        AuthService.registrar_usuario('admin2', 'Admin.1234', 'admin2@ecotech.com', 'admin')
        AuthService.registrar_usuario('rh', 'Hr.1234', 'rh@ecotech.com', 'hr')
        AuthService.registrar_usuario('user', 'User.1234', 'user@ecotech.com', 'user')
    except Exception:
        pass

    # Departamentos
    d1 = Departamento('Desarrollo Sostenible')
    try:
        d1_id = DepartamentoService.crear(d1)
    except IntegrityError:
        print("El departamento ya existe, saltando...")

    d2 = Departamento('I+D')
    try:
        d2_id = DepartamentoService.crear(d2)
    except IntegrityError:
        print("El departamento ya existe, saltando...")
    
    # Proyectos
    p1_id = ProyectoService.crear(Proyecto('Panel Solar Verde', 'Optimización de paneles solares', date(2025,1,10)))
    p2_id = ProyectoService.crear(Proyecto('Agua Limpia', 'Tratamiento sustentable de aguas', date(2025,2,1)))

    # Empleados
    e1_id = EmpleadoService.crear(Empleado('Ana Pérez', date(2024,3,1), 1200000, email='ana@ecotech.com', direccion='Av. Uno 123', telefono='912345678', departamento_id=d1_id))
    e2_id = EmpleadoService.crear(Empleado('Juan Soto', date(2023,6,15), 1100000, email='juan@ecotech.com', direccion='Calle Dos 456', telefono='987654321', departamento_id=d2_id))

    # Asignaciones
    AsignacionService.asignar_empleado_a_proyecto(e1_id, p1_id, 'Líder')
    AsignacionService.asignar_empleado_a_proyecto(e2_id, p1_id, 'Miembro')
    AsignacionService.asignar_empleado_a_proyecto(e2_id, p2_id, 'Miembro')

    # Registro de tiempo
    RegistroTiempoService.crear(RegistroTiempo(e1_id, p1_id, date(2025,10,1), 6.5, 'Investigación'))
    RegistroTiempoService.crear(RegistroTiempo(e2_id, p1_id, date(2025,10,2), 4.0, 'Modelado'))
    RegistroTiempoService.crear(RegistroTiempo(e2_id, p2_id, date(2025,10,3), 5.0, 'Pruebas'))

if __name__ == '__main__':
    main()
