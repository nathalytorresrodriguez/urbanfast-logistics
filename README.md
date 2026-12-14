# UrbanFast Logistics S. A.

Proyecto de análisis de datos operacionales desarrollado para la asignatura Ciencia de Datos de IACC.

**Autora:** Nathaly Torres Rodríguez

## Propósito del proyecto

Analizar el desempeño operacional de UrbanFast Logistics S. A. mediante el procesamiento y la visualización de datos, con el propósito de identificar factores asociados al cumplimiento de los plazos de entrega y apoyar la toma de decisiones relacionadas con la eficiencia operativa, la asignación de recursos y el control de costos.

## Estructura del proyecto

- **datos:** conjunto de datos original.
  - **prueba:** dataset ficticio de 36 registros utilizado para validar la actualización del proyecto.
- **notebooks:** notebook principal con el análisis, la documentación y los resultados.
- **scripts:** funciones reutilizables desarrolladas en Python.
- **dashboards:** dashboard exploratorio del desempeño logístico.
  - **prueba:** dashboard generado a partir del dataset de prueba.
- **resultados:** archivos de salida y resultados almacenados mediante Joblib.
- **documentacion:** informe final del proyecto.

## Herramientas utilizadas

- Python
- Google Colab
- Git y GitHub
- Markdown

## Librerías utilizadas

- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Joblib

## Instrucciones de ejecución

1. Descargar el repositorio desde GitHub mediante la opción **"Code → Download ZIP"** y descomprimir el archivo en el computador.
2. Abrir Google Colab y cargar el archivo "analisis_principal_urbanfast.ipynb", ubicado en la carpeta "notebooks".
3. Subir al almacenamiento de sesión de Google Colab los archivos "dataset_set_C_logistica_ultima_milla.xlsx" y "funciones_analisis.py", ubicados en las carpetas "datos" y "scripts", respectivamente.
4. Seleccionar **"Entorno de ejecución → Ejecutar todo"** para ejecutar el notebook completo.
5. Verificar que la ejecución finalice sin errores y que se generen los siguientes archivos:
   - "dashboard_urbanfast.png"
   - "reporte_operaciones.xlsx"
   - "reporte_gestion_control.xlsx"
   - "resultados_urbanfast.joblib"

El procedimiento fue probado satisfactoriamente utilizando los archivos descargados desde el repositorio de GitHub.

## Validación con nuevos datos

Para comprobar la capacidad de actualización del proyecto, se incorporó un dataset ficticio de 36 registros en la carpeta "datos/prueba".

Para reproducir esta prueba, se deben seguir las instrucciones de ejecución anteriores, utilizando el dataset de prueba en lugar del original.

El dashboard obtenido mediante esta validación se encuentra disponible en la carpeta "dashboards/prueba".
