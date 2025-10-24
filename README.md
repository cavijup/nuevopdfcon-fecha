# 📅 PDF Fecha - Agregar Fechas a PDFs

Una aplicación web moderna y fácil de usar para agregar fechas a documentos PDF de forma rápida y sencilla.

## ✨ Características

- 🎨 **Interfaz moderna**: Diseño atractivo y fácil de usar
- 📁 **Carga múltiple**: Procesa varios PDFs a la vez
- 📅 **Fechas flexibles**: Usa la fecha actual o selecciona una personalizada
- ⚙️ **Configuración avanzada**: Ajusta posición, tamaño y alineación del texto
- 📄 **Control de páginas**: Procesa todas las páginas o solo la primera
- 📥 **Descarga automática**: Los archivos procesados se descargan como ZIP
- 🚀 **Procesamiento rápido**: Optimizado para manejar archivos grandes

## 🚀 Instalación y Uso

### Requisitos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Instalación

1. **Clona o descarga el proyecto**
```bash
git clone <tu-repositorio>
cd pdfFecha_nuevo
```

2. **Instala las dependencias**
```bash
pip install -r requirements.txt
```

3. **Ejecuta la aplicación**
```bash
streamlit run app.py
```

4. **Abre tu navegador**
La aplicación se abrirá automáticamente en `http://localhost:8501`

## 🎯 Cómo usar

1. **Carga tus PDFs**: Arrastra y suelta o selecciona los archivos PDF
2. **Configura la fecha**: Usa la fecha actual o selecciona una personalizada
3. **Ajusta la posición**: Modifica las coordenadas X,Y en la barra lateral
4. **Personaliza el estilo**: Cambia el tamaño y alineación de la fuente
5. **Selecciona páginas**: Elige procesar todas las páginas o solo la primera
6. **Procesa**: Haz clic en "Procesar PDFs"
7. **Descarga**: Los archivos procesados se descargan automáticamente como ZIP

## 📁 Estructura del proyecto

```
pdfFecha_nuevo/
├── app.py                 # Aplicación principal de Streamlit
├── pdfFecha_nuevo.py     # Script original (funcionalidad base)
├── requirements.txt      # Dependencias de Python
└── README.md            # Este archivo
```

## 🔧 Configuración avanzada

### Posición del texto
- **X**: Posición horizontal (0 = izquierda, 1000 = derecha)
- **Y**: Posición vertical (0 = arriba, 1000 = abajo)

### Estilo de fuente
- **Tamaño**: De 6 a 20 puntos
- **Alineación**: Izquierda, Centro o Derecha

### Páginas a procesar
- **Todas las páginas**: Agrega la fecha a cada página del PDF
- **Solo la primera**: Agrega la fecha únicamente a la primera página

## 🚀 Opciones de Despliegue

### 1. Streamlit Cloud (Recomendado - Gratis)
- **Ventajas**: Gratis, fácil configuración, actualizaciones automáticas
- **Pasos**:
  1. Sube tu código a GitHub
  2. Ve a [share.streamlit.io](https://share.streamlit.io)
  3. Conecta tu repositorio
  4. ¡Listo! Tu app estará disponible públicamente

### 2. Heroku
- **Ventajas**: Popular, buena documentación
- **Pasos**:
  1. Crea un `Procfile` con: `web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
  2. Sube a Heroku
  3. Configura las variables de entorno

### 3. Railway
- **Ventajas**: Moderno, fácil de usar
- **Pasos**:
  1. Conecta tu repositorio de GitHub
  2. Railway detecta automáticamente que es una app de Streamlit
  3. Despliega con un clic

### 4. DigitalOcean App Platform
- **Ventajas**: Buena performance, escalable
- **Pasos**:
  1. Conecta tu repositorio
  2. Configura como aplicación web
  3. Especifica el comando: `streamlit run app.py`

### 5. VPS propio (Ubuntu/CentOS)
- **Ventajas**: Control total, más económico a largo plazo
- **Pasos**:
  1. Instala Python y las dependencias
  2. Usa nginx como proxy reverso
  3. Configura SSL con Let's Encrypt

## 🛠️ Desarrollo

### Estructura del código
- `app.py`: Interfaz principal de Streamlit
- `pdfFecha_nuevo.py`: Funciones base para procesar PDFs
- `requirements.txt`: Dependencias del proyecto

### Personalización
Puedes modificar fácilmente:
- Colores y estilos en el CSS embebido
- Posiciones por defecto del texto
- Formatos de fecha aceptados
- Estilos de fuente disponibles

## 📝 Notas técnicas

- **PyMuPDF**: Biblioteca para manipular PDFs
- **Streamlit**: Framework para crear aplicaciones web
- **Procesamiento**: Los archivos se procesan en memoria para mayor eficiencia
- **Compatibilidad**: Funciona con PDFs de cualquier tamaño

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si tienes ideas para mejorar la aplicación:
1. Haz fork del proyecto
2. Crea una rama para tu feature
3. Haz commit de tus cambios
4. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

---

**¡Disfruta agregando fechas a tus PDFs! 🎉**
