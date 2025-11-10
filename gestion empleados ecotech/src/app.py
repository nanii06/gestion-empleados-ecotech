import re
from datetime import datetime
from tabulate import tabulate
from services import (AuthService, EmpleadoService, DepartamentoService, ProyectoService, AsignacionService, RegistroTiempoService)
from models import Empleado, Departamento, Proyecto, RegistroTiempo
from db import get_connection

def input_date(prompt: str) -> datetime:
    s = input(prompt + ' (YYYY-MM-DD): ').strip()
    y,m,d = map(int, s.split('-'))
    return datetime(y,m,d)

def pause():
    input('\nContinuar...')

def login():
    print('== Login ==')
    u = input('Usuario: ')
    p = input('Contraseña: ')
    return AuthService.login(u, p)

def menu(user):
    while True:
        print('\n=== EcoTech ES2 (usuario:', user.username, ') ===')
        print('1) Empleados  2) Departamentos  3) Proyectos  4) Asignaciones  5) Tiempo  6) Salir')
        op = input('> ').strip()
        if op == '1':
            if not user.puede('ver'): print('No autorizado'); continue
            emps = EmpleadoService.listar()
            print(tabulate(emps, headers='keys', tablefmt='grid'))
            if user.puede('crear'):
                print('a) crear   b) actualizar   c) eliminar   Enter=volver')
                sub = input('> ').strip()
                
            #--------------------
                if sub == 'a':
                    while True:
                        nombre = input("nombre: ")

                        if not nombre:
                            print("el nombre no puede estar vacio. intenta nuevamente")
                            continue
                      
                        if len(nombre) < 3: 
                            print("ingresa un nombre y apellido valido")
                            continue
                        break
                    # Validar fecha
                    while True:
                        fecha_inicio = input("Fecha inicio (YYYY-MM-DD): ").strip()
                        if not fecha_inicio:
                            print(" La fecha no puede estar vacía.")
                            continue
                        try:
                            fecha_inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
                            break
                        except ValueError:
                            print(" Formato de fecha incorrecto. Usa el formato YYYY-MM-DD.")

                    # Validar salario
                    while True:
                        salario_input = input("Salario: ").strip()
                        if not salario_input:
                            print("El salario no puede estar vacío.")
                            continue
                        try:
                            salario = float(salario_input)
                            if salario <= 0:
                                print("El salario debe ser mayor que 0.")
                                continue
                            break
                        except ValueError:
                            print("Solo se permiten números en el salario.")

                    # Validar dirección
                    while True:
                        direccion = input("Dirección: ").strip()
                        if not direccion:
                            print("La dirección no puede estar vacía.")
                            continue
                        break

                    telefono = input("Teléfono: ").strip()

                    # Validar email
                    import re
                    while True:
                        email = input("Correo electrónico: ").strip()
                        if not email:
                            print("El correo no puede estar vacío.")
                            continue
                        if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
                            print("Formato de correo inválido. Ejemplo: usuario@dominio.com")
                            continue
                        break

                    # Validar departamento
                    while True:
                        dep = input("Departamento ID (vacío si no): ").strip().lower()
                        if dep in ["", "no"]:
                            dep = None
                            break
                        if dep.isdigit():
                            dep = int(dep)
                            break
                        else:
                            print(" Solo se permiten números o dejar vacío.")

                    # Crear empleado
                    eid = EmpleadoService.crear(Empleado(nombre, fecha_inicio, salario, direccion, telefono, email, dep))
                    print(f" Empleado creado con ID {eid}")
                #-------------------------
                
                elif sub == 'b':
                    id_ = input("ID del empleado: ").strip()
                    if not id_.isdigit():
                        print("El ID del empleado debe ser numérico.")
                        continue
                    id_ = int(id_)

                    campo = input("Campo a actualizar (nombre, salario, direccion, telefono, email, departamento_id, fecha_inicio): ").strip().lower()
                    valor = input("Nuevo valor: ").strip()
                    # Validaciones por campo
                    if campo == "salario":
                        if not valor:
                            print("El salario no puede estar vacío.")
                            continue
                        try:
                            valor = float(valor)
                            if valor <= 0:
                                print(" El salario debe ser mayor que 0.")
                                continue
                        except ValueError:
                            print(" Error: El salario debe ser un número válido.")
                            continue
                    elif campo == "direccion":
                        if not valor:
                            print(" La dirección no puede estar vacía.")
                            continue
                        if len(valor) < 3:
                            print(" La dirección es demasiado corta.")
                            continue
                    elif campo == "email":
                        if not valor:
                            print("El correo no puede estar vacío.")
                            continue
                        if not re.match(r'^[\\w\\.-]+@[\\w\\.-]+\\.\\w+$', valor):
                            print("Formato de correo inválido. Ejemplo: usuario@dominio.com")
                            continue
                    elif campo == "departamento_id":
                        if valor == "" or valor.lower() == "no":
                            valor = None
                        elif valor.isdigit():
                            valor = int(valor)
                        else:
                            print("El ID del departamento debe ser numérico o dejarse vacío.")
                            continue
                    elif campo == "fecha_inicio":
                        if not valor:
                            print("La fecha no puede estar vacía.")
                            continue
                        try:
                            datetime.strptime(valor, "%Y-%m-%d")
                        except ValueError:
                            print(" Formato de fecha incorrecto. Usa YYYY-MM-DD (ejemplo: 2024-05-17).")
                            continue
                    elif campo == "telefono":
                        if not valor:
                            print("El teléfono no puede estar vacío.")
                            continue
                        if not valor.isdigit():
                            print("El teléfono solo debe contener números.")
                            continue
                    elif campo == "nombre":
                        if not valor:
                            print("El nombre no puede estar vacío.")
                            continue
                        if len(valor) < 2:
                            print("El nombre es demasiado corto.")
                            continue
                    else:
                        print(" Campo no reconocido. Intenta con: nombre, salario, direccion, telefono, email, departamento_id, fecha_inicio.")
                        continue
                    # Actualizar en BD
                    try:
                        EmpleadoService.actualizar(id_, **{campo: valor})
                        print(f"Empleado {id_} actualizado correctamente (campo: {campo}).")
                    except Exception as e:
                        print(f" Error al actualizar: {e}")
                    pause()
                    EmpleadoService.actualizar(id_, **{campo: valor}); print('Actualizado'); 
                    pause()
                #-------------------------


                elif sub == 'c':
                     id_ = input("ID del empleado: ").strip()
                     if not id_.isdigit():
                        print("El ID del empleado debe ser numérico.")
                        continue
                     id_ = int(id_)
                     EmpleadoService.eliminar(id_); print('Eliminado'); pause()
        
        
        elif op == '2':
            if not user.puede('ver'):
                print(" No tienes permisos para ver departamentos.")
                continue

        # Mostrar todos los departamentos
            deps = DepartamentoService.listar()
            print(tabulate(deps, headers='keys', tablefmt='grid'))

            if user.puede('crear'):
                print("a) Crear   b) Actualizar   c) Eliminar   Enter=Volver")
                sub = input("> ").strip().lower()
            #------------
                if sub == 'a':
                    nombre = input("Nombre del departamento: ").strip()
                    if not nombre:
                        print(" El nombre no puede estar vacío.")
                        continue

                    gerente = input("ID del gerente (vacío si no): ").strip()
                    if gerente == "":
                        gerente = None
                    elif not gerente.isdigit():
                        print(" El ID del gerente debe ser numérico.")
                        continue
                    else:
                        gerente = int(gerente)
                    from db import get_connection
                    try:
                        conn = get_connection()
                        with conn.cursor() as cur:
                            #  Verificar si el nombre del departamento ya existe
                            cur.execute("SELECT COUNT(*) AS total FROM departamentos WHERE nombre=%s", (nombre,))
                            existe_nombre = cur.fetchone()["total"]

                            if existe_nombre > 0:
                                print(f" Ya existe un departamento con el nombre '{nombre}'. Usa otro nombre.")
                                conn.close()
                                continue

                            # Si se ingresó un gerente, verificar que exista en empleados
                            if gerente is not None:
                                cur.execute("SELECT COUNT(*) AS total FROM empleados WHERE id=%s", (gerente,))
                                existe_gerente = cur.fetchone()["total"]
                                if existe_gerente == 0:
                                    print(f" No existe ningún empleado con ID {gerente}. No se asignará gerente.")
                                    gerente = None

                        conn.close()
                        did = DepartamentoService.crear(Departamento(nombre, gerente))
                        print(f" Departamento '{nombre}' creado correctamente (ID: {did}).")

                    except Exception as e:
                        if "Duplicate entry" in str(e):
                            print(f" Ya existe un departamento con el nombre '{nombre}'.")
                        else:
                            print(f" Error al crear el departamento: {e}")

                    pause()
                #-------------
                elif sub == 'b':
                    id_ = input("ID del departamento a actualizar: ").strip()
                    if not id_.isdigit():
                        print(" El ID debe ser numérico.")
                        continue
                    id_ = int(id_)

                    nombre = input("Nuevo nombre del departamento: ").strip()
                    gerente = input("Nuevo ID del gerente (empleado): ").strip()

                    if gerente == "":
                        gerente = None
                    elif not gerente.isdigit():
                        print(" El ID del gerente debe ser numérico.")
                        continue
                    else:
                        gerente = int(gerente)

                    try:
                        # Validar que el departamento exista antes de actualizar
                        from db import get_connection
                        conn = get_connection()
                        with conn.cursor() as cur:
                            cur.execute("SELECT COUNT(*) AS total FROM departamentos WHERE id=%s", (id_,))
                            existe = cur.fetchone()["total"]
                        conn.close()

                        if existe == 0:
                            print(f"No existe ningún departamento con ID {id_}.")
                            continue

                        DepartamentoService.actualizar(id_, nombre, gerente)
                        print(f"Departamento ID {id_} actualizado correctamente.")
                    except Exception as e:
                        print(f"Error al actualizar: {e}")

                    pause()

                # -----------
                elif sub == 'c':
                    id_ = input("ID del departamento a eliminar: ").strip()
                    if not id_.isdigit():
                        print(" El ID debe ser numérico.")
                        continue
                    id_ = int(id_)

                    confirm = input(f"¿Seguro que deseas eliminar el departamento {id_}? (si/no): ").strip().lower()
                    if confirm != "si":
                        print(" Operación cancelada.")
                        continue

                    try:
                        # Verificar existencia
                        from db import get_connection
                        conn = get_connection()
                        with conn.cursor() as cur:
                            cur.execute("SELECT COUNT(*) AS total FROM departamentos WHERE id=%s", (id_,))
                            existe = cur.fetchone()["total"]
                        conn.close()

                        if existe == 0:
                            print(f" No existe ningún departamento con ID {id_}.")
                            continue

                        DepartamentoService.eliminar(id_)
                        print(f" Departamento ID {id_} eliminado correctamente.")
                    except Exception as e:
                        print(f" Error al eliminar: {e}")

                    pause()

                    
        elif op == '3':
            if not user.puede('ver'):
                print(" No tienes permisos para ver proyectos.")
                continue

            # Mostrar todos los proyectos actuales
            pros = ProyectoService.listar()
            print(tabulate(pros, headers='keys', tablefmt='grid'))

            if user.puede('crear'):
                print("a) Crear   b) Actualizar   c) Eliminar   Enter=Volver")
                sub = input("> ").strip().lower()

                # --------------------
                if sub == 'a':
                    nombre = input("Nombre del proyecto: ").strip()
                    if not nombre:
                        print("El nombre no puede estar vacío.")
                        continue

                    descripcion = input("Descripción: ").strip()
                    if not descripcion:
                        descripcion = "(sin descripción)"

                    from datetime import datetime
                    while True:
                        fecha_inicio = input("Fecha inicio (YYYY-MM-DD): ").strip()
                        if not fecha_inicio:
                            print("La fecha no puede estar vacía.")
                            continue
                        try:
                            fecha_inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
                            break
                        except ValueError:
                            print("Formato incorrecto. Usa YYYY-MM-DD (ejemplo: 2025-01-10).")

                    # Verificar duplicado
                    from db import get_connection
                    try:
                        conn = get_connection()
                        with conn.cursor() as cur:
                            cur.execute("SELECT COUNT(*) AS total FROM proyectos WHERE nombre=%s", (nombre,))
                            existe = cur.fetchone()["total"]
                        conn.close()

                        if existe > 0:
                            print(f"Ya existe un proyecto con el nombre '{nombre}'. Usa otro.")
                            continue

                        pid = ProyectoService.crear(Proyecto(nombre, descripcion, fecha_inicio))
                        print(f" Proyecto '{nombre}' creado correctamente (ID: {pid}).")

                    except Exception as e:
                        if "Duplicate entry" in str(e):
                            print(f"Ya existe un proyecto con el nombre '{nombre}'.")
                        else:
                            print(f" Error al crear el proyecto: {e}")
                    pause()

                # --------------------
                elif sub == 'b':
                    id_ = input("ID del proyecto a actualizar: ").strip()
                    if not id_.isdigit():
                        print(" El ID debe ser numérico.")
                        continue
                    id_ = int(id_)

                    campo = input("Campo a actualizar (nombre, descripcion, fecha_inicio): ").strip().lower()
                    valor = input("Nuevo valor: ").strip()

                    from datetime import datetime

                    if campo == "nombre":
                        if not valor:
                            print(" El nombre no puede estar vacío.")
                            continue

                    elif campo == "descripcion":
                        if not valor:
                            valor = "(sin descripción)"

                    elif campo == "fecha_inicio":
                        if not valor:
                            print(" La fecha no puede estar vacía.")
                            continue
                        try:
                            datetime.strptime(valor, "%Y-%m-%d")
                        except ValueError:
                            print(" Formato incorrecto. Usa YYYY-MM-DD.")
                            continue
                    else:
                        print(" Campo no válido. Usa: nombre, descripcion o fecha_inicio.")
                        continue

                    try:
                        ProyectoService.actualizar(id_, campo, valor)
                        print(f" Proyecto ID {id_} actualizado correctamente.")
                    except Exception as e:
                        print(f" Error al actualizar: {e}")
                    pause
                    ()

                # -------------------- 
                elif sub == 'c':
                    id_ = input("ID del proyecto a eliminar: ").strip()
                    if not id_.isdigit():
                        print("El ID debe ser numérico.")
                        continue
                    id_ = int(id_)

                    confirm = input(f"¿Seguro que deseas eliminar el proyecto {id_}? (si/no): ").strip().lower()
                    if confirm != "si":
                        print(" Operación cancelada.")
                        continue

                    try:
                        from db import get_connection
                        conn = get_connection()
                        with conn.cursor() as cur:
                            cur.execute("SELECT COUNT(*) AS total FROM proyectos WHERE 3" \
                            "id=%s", (id_,))
                            existe = cur.fetchone()["total"]
                        conn.close()

                        if existe == 0:
                            print(f" No existe ningún proyecto con ID {id_}.")
                            continue

                        ProyectoService.eliminar(id_)
                        print(f" Proyecto ID {id_} eliminado correctamente.")
                    except Exception as e:
                        print(f"Error al eliminar: {e}")
                    pause()

        elif op == '4':
            if not user.puede('asignar'):
                print(" No tienes permisos para administrar asignaciones.")
                continue

            print("a) Asignar empleado a proyecto   b) Desasignar empleado de proyecto   Enter=Volver")
            sub = input("> ").strip().lower()

            from db import get_connection

            # -------------------- 
            if sub == 'a':
                emp = input("ID del empleado: ").strip()
                pro = input("ID del proyecto: ").strip()

                # Validaciones básicas
                if not emp.isdigit() or not pro.isdigit():
                    print(" Los IDs deben ser numéricos.")
                    continue

                emp = int(emp)
                pro = int(pro)

                # Validar existencia de empleado y proyecto
                try:
                    conn = get_connection()
                    with conn.cursor() as cur:
                        cur.execute("SELECT COUNT(*) AS total FROM empleados WHERE id=%s", (emp,))
                        existe_emp = cur.fetchone()["total"]

                        cur.execute("SELECT COUNT(*) AS total FROM proyectos WHERE id=%s", (pro,))
                        existe_pro = cur.fetchone()["total"]

                        if existe_emp == 0:
                            print(f" No existe ningún empleado con ID {emp}.")
                            conn.close()
                            continue

                        if existe_pro == 0:
                            print(f" No existe ningún proyecto con ID {pro}.")
                            conn.close()
                            continue

                        # Verificar si ya está asignado
                        cur.execute("""
                            SELECT COUNT(*) AS total 
                            FROM empleado_proyecto 
                            WHERE empleado_id=%s AND proyecto_id=%s
                        """, (emp, pro))
                        ya_asignado = cur.fetchone()["total"]

                        if ya_asignado > 0:
                            print(f" El empleado {emp} ya está asignado al proyecto {pro}.")
                            conn.close()
                            continue

                    conn.close()
                except Exception as e:
                    print(f"Error al verificar datos: {e}")
                    continue

                # Ingresar rol del empleado en el proyecto
                rol = input("Rol en el proyecto (ejemplo: Líder, Desarrollador, etc.): ").strip()
                if not rol:
                    rol = "Miembro"

                # Ejecutar asignación
                try:
                    AsignacionService.asignar_empleado_a_proyecto(emp, pro, rol)
                    print(f" Empleado {emp} asignado correctamente al proyecto {pro} como '{rol}'.")
                except Exception as e:
                    if "Duplicate entry" in str(e):
                        print(f" Ya existe esta asignación (empleado {emp} → proyecto {pro}).")
                    else:
                        print(f" Error al asignar empleado: {e}")

                pause()

            # -------------------- 
            elif sub == 'b':
                emp = input("ID del empleado: ").strip()
                pro = input("ID del proyecto: ").strip()

                if not emp.isdigit() or not pro.isdigit():
                    print(" Los IDs deben ser numéricos.")
                    continue

                emp = int(emp)
                pro = int(pro)

                # Confirmación
                confirm = input(f"¿Seguro que deseas desasignar al empleado {emp} del proyecto {pro}? (si/no): ").strip().lower()
                if confirm != "si":
                    print(" Operación cancelada.")
                    continue

                try:
                    conn = get_connection()
                    with conn.cursor() as cur:
                        cur.execute("""
                            SELECT COUNT(*) AS total 
                            FROM empleado_proyecto 
                            WHERE empleado_id=%s AND proyecto_id=%s
                        """, (emp, pro))
                        existe = cur.fetchone()["total"]
                    conn.close()

                    if existe == 0:
                        print(f"No existe ninguna asignación entre el empleado {emp} y el proyecto {pro}.")
                        continue

                    AsignacionService.desasignar_empleado_de_proyecto(emp, pro)
                    print(f" Empleado {emp} desasignado correctamente del proyecto {pro}.")
                except Exception as e:
                    print(f" Error al desasignar empleado: {e}")

                pause()

        elif op == '5':
            if not user.puede('ver'):
                print(" No tienes permisos para ver o registrar tiempo.")
                continue

            print("a) Listar registros   b) Agregar registro   Enter=Volver")
            sub = input("> ").strip().lower()

            from db import get_connection
            from datetime import datetime

            # -------------------- 
            if sub == 'a':
                try:
                    registros = RegistroTiempoService.listar()
                    if len(registros) == 0:
                        print(" No hay registros de tiempo disponibles.")
                    else:
                        print(tabulate(registros, headers="keys", tablefmt="grid"))
                except Exception as e:
                    print(f" Error al listar registros de tiempo: {e}")
                pause()

            # -------------------- 
            elif sub == 'b':
                emp = input("ID del empleado: ").strip()
                pro = input("ID del proyecto: ").strip()

                # Validaciones de IDs
                if not emp.isdigit() or not pro.isdigit():
                    print(" Los IDs deben ser numéricos.")
                    continue

                emp = int(emp)
                pro = int(pro)

                # Validar existencia de empleado y proyecto
                try:
                    conn = get_connection()
                    with conn.cursor() as cur:
                        cur.execute("SELECT COUNT(*) AS total FROM empleados WHERE id=%s", (emp,))
                        existe_emp = cur.fetchone()["total"]

                        cur.execute("SELECT COUNT(*) AS total FROM proyectos WHERE id=%s", (pro,))
                        existe_pro = cur.fetchone()["total"]
                    conn.close()

                    if existe_emp == 0:
                        print(f" No existe ningún empleado con ID {emp}.")
                        continue

                    if existe_pro == 0:
                        print(f" No existe ningún proyecto con ID {pro}.")
                        continue
                except Exception as e:
                    print(f" Error al verificar datos: {e}")
                    continue

                # Validar fecha
                while True:
                    fecha = input("Fecha del registro (YYYY-MM-DD): ").strip()
                    if not fecha:
                        print(" La fecha no puede estar vacía.")
                        continue
                    try:
                        fecha = datetime.strptime(fecha, "%Y-%m-%d").date()
                        break
                    except ValueError:
                        print(" Formato incorrecto. Usa YYYY-MM-DD (ejemplo: 2025-01-15).")

                # Validar horas
                while True:
                    horas_input = input("Horas trabajadas: ").strip()
                    if not horas_input:
                        print(" Las horas no pueden estar vacías.")
                        continue
                    try:
                        horas = float(horas_input)
                        if horas <= 0:
                            print(" Las horas deben ser mayores que 0.")
                            continue
                        break
                    except ValueError:
                        print(" Solo se permiten números en las horas trabajadas (ej: 4 o 4.5).")

                descripcion = input("Descripción del trabajo realizado: ").strip()
                if not descripcion:
                    descripcion = "(sin descripción)"

                # Crear registro de tiempo
                try:
                    rt = RegistroTiempo(emp, pro, fecha, horas, descripcion)
                    RegistroTiempoService.crear(rt)
                    print(f" Registro de tiempo agregado correctamente (Empleado {emp}, Proyecto {pro}).")
                except Exception as e:
                    print(f" Error al registrar el tiempo: {e}")

                pause()

        elif op == '6':
            break

if __name__ == '__main__':
    try:
        user = login()
        menu(user)
    except PermissionError as e:
        print(e)
