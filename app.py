import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. Configuración de la página
st.set_page_config(
    page_title="Dashboard de Ventas",
    page_icon="💰",
    layout="wide"
)

# Título principal
st.title("💰 Dashboard de Control de Ventas")
st.markdown("---")

# 2. Sidebar (Barra Lateral)
st.sidebar.header("Filtros del Negocio")
tienda = st.sidebar.selectbox("Selecciona la Tienda:", ["Tienda Central", "Tienda Norte", "Tienda Online"])
descuento = st.sidebar.slider("Porcentaje de Descuento Promedio (%):", 0, 50, 10)

# 3. Contenido principal (2 Columnas)
col1, col2 = st.columns(2)

with col1:
    st.header(f"🏪 Reporte: {tienda}")
    st.write(f"Aplicando un {descuento}% de descuento promedio para las proyecciones.")
    
    # Botón interactivo simple
    if st.button("🔄 Recalcular Inventario"):
        st.success("¡Inventario sincronizado correctamente!")

with col2:
    st.header("📊 Tendencia de Ventas Semanales")
    
    # Generamos datos simples: 7 días de la semana
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    ventas_base = [120, 150, 110, 180, 240, 310, 280]
    
    # Restamos el descuento de forma matemática simple para modificar el gráfico
    ventas_finales = [v * (1 - descuento/100) for v in ventas_base]
    
    data = pd.DataFrame({
        'Día': dias,
        'Monto Vendido ($)': ventas_finales
    })
    
    # Crear gráfico de barras sencillo
    fig = px.bar(data, x='Día', y='Monto Vendido ($)', title="Ingresos Estimados por Día", color_discrete_sequence=['#2E7D32'])
    st.plotly_chart(fig, use_container_width=True)

# 4. Sección de Métricas
st.markdown("---")
st.header("📈 Indicadores Clave (KPIs)")

col_m1, col_m2, col_m3, col_m4 = st.columns(4)
with col_m1:
    st.metric("Total Ventas", f"${sum(ventas_finales):,.0f}", "+8%")
with col_m2:
    st.metric("Ticket Promedio", f"${np.mean(ventas_finales):,.1f}", "1.5%")
with col_m3:
    st.metric("Clientes Nuevos", "450", "12%")
with col_m4:
    st.metric("Productos en Stock", "1,200", "-5%")

# 5. Tabla de datos
st.markdown("---")
st.header("📋 Detalle de la Semana")
st.dataframe(data, use_container_width=True, hide_index=True)

# Footer
st.markdown("---")
st.markdown("**Panel administrativo simplificado** 💻")
