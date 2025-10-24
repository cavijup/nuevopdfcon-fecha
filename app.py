import streamlit as st
import fitz  # PyMuPDF
import os
import tempfile
from datetime import datetime
import zipfile
from io import BytesIO

# Configuración de la página
st.set_page_config(
    page_title="PDF Fecha - Agregar Fechas a PDFs",
    page_icon="📅",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para una interfaz más atractiva
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    
    .main-header h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: bold;
    }
    
    .main-header p {
        margin: 0.5rem 0 0 0;
        font-size: 1.2rem;
        opacity: 0.9;
    }
    
    .upload-section {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        border: 2px dashed #dee2e6;
        text-align: center;
        margin: 1rem 0;
    }
    
    .success-message {
        background: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    
    .info-box {
        background: #e3f2fd;
        color: #1565c0;
        padding: 1rem;
        border-radius: 5px;
        border-left: 4px solid #2196f3;
        margin: 1rem 0;
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
    }
</style>
""", unsafe_allow_html=True)

def add_text_to_pdf(input_pdf, output_pdf, text_items, pages="all"):
    """
    Inserta texto (por ejemplo una fecha) en el/los PDF.
    """
    doc = fitz.open(input_pdf)
    
    if pages == "all":
        page_idxs = range(len(doc))
    elif pages == "first":
        page_idxs = [0]
    else:
        page_idxs = pages
    
    for i in page_idxs:
        page = doc[i]
        for ti in text_items:
            rect = fitz.Rect(ti["x"], ti["y"], ti["x"] + 200, ti["y"] + 50)
            page.insert_textbox(
                rect,
                ti["text"],
                fontname=ti.get("fontname", "helv"),
                fontsize=ti.get("fontsize", 10),
                color=ti.get("color", (0, 0, 0)),
                rotate=ti.get("rotate", 0),
                align=ti.get("align", 0),
            )
    
    doc.save(output_pdf)
    doc.close()

def main():
    # Header principal
    st.markdown("""
    <div class="main-header">
        <h1>📅 PDF Fecha</h1>
        <p>Agrega fechas a tus documentos PDF de forma rápida y sencilla</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar para configuración
    with st.sidebar:
        st.header("⚙️ Configuración")
        
        # Selector de fecha
        st.subheader("📅 Fecha a agregar")
        fecha_opcion = st.radio(
            "Selecciona una opción:",
            ["Usar fecha actual", "Seleccionar fecha personalizada"]
        )
        
        if fecha_opcion == "Usar fecha actual":
            fecha = datetime.now().strftime("%d/%m/%Y")
            st.info(f"Fecha seleccionada: **{fecha}**")
        else:
            fecha = st.date_input("Selecciona la fecha:", value=datetime.now())
            fecha = fecha.strftime("%d/%m/%Y")
        
        st.divider()
        
        # Configuración de posición
        st.subheader("📍 Posición del texto")
        col1, col2 = st.columns(2)
        
        with col1:
            x_pos = st.number_input("Posición X:", min_value=0, max_value=1000, value=288, step=10)
        
        with col2:
            y_pos = st.number_input("Posición Y:", min_value=0, max_value=1000, value=790, step=10)
        
        # Configuración de fuente
        st.subheader("🔤 Estilo de fuente")
        font_size = st.slider("Tamaño de fuente:", min_value=6, max_value=20, value=10)
        
        font_align = st.selectbox(
            "Alineación:",
            ["Izquierda", "Centro", "Derecha"],
            index=0
        )
        
        align_map = {"Izquierda": 0, "Centro": 1, "Derecha": 2}
        
        # Páginas a procesar
        st.subheader("📄 Páginas a procesar")
        pages_option = st.selectbox(
            "Selecciona:",
            ["Todas las páginas", "Solo la primera página"]
        )
        
        pages = "all" if pages_option == "Todas las páginas" else "first"
    
    # Área principal
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="upload-section">
            <h3>📁 Carga tus archivos PDF</h3>
            <p>Arrastra y suelta tus archivos PDF aquí o haz clic para seleccionar</p>
        </div>
        """, unsafe_allow_html=True)
        
        uploaded_files = st.file_uploader(
            "Selecciona archivos PDF:",
            type=['pdf'],
            accept_multiple_files=True,
            help="Puedes seleccionar múltiples archivos PDF a la vez"
        )
    
    with col2:
        st.markdown("""
        <div class="info-box">
            <h4>💡 Consejos:</h4>
            <ul>
                <li>Ajusta la posición X,Y en la barra lateral</li>
                <li>Puedes procesar múltiples PDFs a la vez</li>
                <li>Los archivos se descargarán como ZIP</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Procesar archivos
    if uploaded_files:
        st.markdown("---")
        
        # Mostrar archivos cargados
        st.subheader("📋 Archivos cargados")
        for i, file in enumerate(uploaded_files, 1):
            st.write(f"{i}. {file.name} ({file.size:,} bytes)")
        
        # Botón de procesamiento
        if st.button("🚀 Procesar PDFs", type="primary", use_container_width=True):
            with st.spinner("Procesando archivos..."):
                processed_files = []
                
                # Configurar elementos de texto
                text_items = [
                    {
                        "text": fecha,
                        "x": x_pos,
                        "y": y_pos,
                        "fontname": "helv",
                        "fontsize": font_size,
                        "color": (0, 0, 0),
                        "rotate": 0,
                        "align": align_map[font_align]
                    }
                ]
                
                # Procesar cada archivo
                for uploaded_file in uploaded_files:
                    try:
                        # Crear archivo temporal
                        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                            tmp_file.write(uploaded_file.getvalue())
                            tmp_file_path = tmp_file.name
                        
                        # Crear archivo de salida temporal
                        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as output_tmp:
                            output_tmp_path = output_tmp.name
                        
                        # Procesar PDF
                        add_text_to_pdf(tmp_file_path, output_tmp_path, text_items, pages=pages)
                        
                        # Leer archivo procesado
                        with open(output_tmp_path, 'rb') as f:
                            processed_files.append((f.read(), uploaded_file.name))
                        
                        # Limpiar archivos temporales
                        os.unlink(tmp_file_path)
                        os.unlink(output_tmp_path)
                        
                    except Exception as e:
                        st.error(f"Error procesando {uploaded_file.name}: {str(e)}")
                
                if processed_files:
                    # Crear archivo ZIP
                    zip_buffer = BytesIO()
                    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                        for file_data, filename in processed_files:
                            # Agregar prefijo a los nombres de archivo
                            new_filename = f"con_fecha_{filename}"
                            zip_file.writestr(new_filename, file_data)
                    
                    zip_buffer.seek(0)
                    
                    # Mostrar mensaje de éxito
                    st.markdown(f"""
                    <div class="success-message">
                        <h4>✅ ¡Procesamiento completado!</h4>
                        <p>Se procesaron {len(processed_files)} archivo(s) exitosamente.</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Botón de descarga
                    st.download_button(
                        label="📥 Descargar PDFs procesados",
                        data=zip_buffer.getvalue(),
                        file_name=f"pdfs_con_fecha_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip",
                        mime="application/zip",
                        type="primary",
                        use_container_width=True
                    )
                    
                    # Mostrar vista previa de la configuración
                    with st.expander("🔍 Ver configuración aplicada"):
                        st.json({
                            "fecha": fecha,
                            "posición_x": x_pos,
                            "posición_y": y_pos,
                            "tamaño_fuente": font_size,
                            "alineación": font_align,
                            "páginas": pages_option,
                            "archivos_procesados": len(processed_files)
                        })

if __name__ == "__main__":
    main()
