import pandas as pd
from repositories import EmpleadoRepo, DepartamentoRepo, ProyectoRepo, RegistroTiempoRepo

def export_empleados_xlsx(path: str):
    df = pd.DataFrame(EmpleadoRepo.listar())
    df.to_excel(path, index=False)

def export_proyectos_xlsx(path: str):
    df = pd.DataFrame(ProyectoRepo.listar())
    df.to_excel(path, index=False)

def export_registros_tiempo_xlsx(path: str):
    df = pd.DataFrame(RegistroTiempoRepo.listar())
    df.to_excel(path, index=False)

def horas_por_empleado_proyecto_xlsx(path: str):
    df = pd.DataFrame(RegistroTiempoRepo.listar())
    if not df.empty:
        piv = df.pivot_table(index=['empleado', 'proyecto'], values='horas', aggfunc='sum').reset_index()
        piv.to_excel(path, index=False)
    else:
        pd.DataFrame(columns=['empleado','proyecto','horas']).to_excel(path, index=False)
