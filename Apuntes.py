import streamlit as st


# Si no se especifica configuración, Streamlit usa valores por defecto
# como el fondo centrado y el logo de Streamlit en la pestaña

st.set_page_config(
    page_title="Mi app de apuntes", # Nombre que aparece en la pestaña del navegador
    page_icon=":dragon_face:", # Icono de la pestaña del navegador (Fuente: Copiar y pegar emoticono, Material Symbols
    # o imágenes propias)
    layout="wide", # Cómo se distribuye el contenido de la página
    initial_sidebar_state="expanded",
    menu_items={ # Permite añadir enlaces en el menú desplegable de 3 puntos en la esquina de la app
        'Get Help': 'https://github.com/Almudena-sb',
        'Report a bug': 'https://github.com/Almudena-sb',
        'About': '''
            ## Dashboard de Análisis de Datos
            Proyecto desarrollado por **Almudena Sanchez** (Técnica en DAM & Especialista en Big Data/IA).
            *Construido con Python y Streamlit.*
        '''
    }
)

# session_state persiste datos que no deberían borrarse al reejecutar el script
# Si en st.session_state no existe seccion_activa, créala con el valor de None

if "seccion_activa" not in st.session_state:
    st.session_state.seccion_activa = None

# Título de la página
st.title("Apuntes de Python")


# Barra lateral
st.sidebar.image("Logo.png", width="stretch")
st.sidebar.write("Menú:")
st.sidebar.write("Elementos de Python")

# Botones
if st.sidebar.button("Strings"):
    # Si Strings ya está abierto, ciérralo.
    if st.session_state.seccion_activa == "Strings":
        st.session_state.seccion_activa = None
     # Si no, ábrelo
    else:
        st.session_state.seccion_activa = "Strings"

# Si está abierto, muestra este contenido.
if st.session_state.seccion_activa == "Strings":
    st.header("Strings")
    st.write("Un **string** es una cadena de texto encerrada entre comillas simples o dobles. Son inmutables.")
    st.markdown("##### Índices y Slicing")
    st.code(
        '''saludo = "Hola, Python"

print(saludo[0])        # Índices de izquierda a derecha
print(saludo[-1])       # Índices de derecha a izquierda
print(len(saludo))      # Longitud
print(saludo[0:4])      # Slicing: texto[inicio:fin:paso]
print(saludo[::2])      # De 2 en 2''',
        language="python",
    )
    st.markdown("##### Concatenación de Strings")
    st.code(
        '''str1 = "Hello "
str2 = "there"

print(str1 + str2)      # Hello there'''
        ,language="python"
    )
    st.markdown("##### Inmutabilidad")
    st.code(
        '''saludo = "Hola"
saludo[0] = "J"             # TypeError: los strings no se pueden modificar
saludo = "J" + saludo[1:]   # Se crea uno nuevo: "Jola"'''
        ,language='python'
    )
    st.markdown("##### f-strings")
    st.code(
        '''nombre = "Almudena"
        
print(f"Hola, {nombre}")    # Hola, Almudena''',
        language="python",

    )
    st.markdown("##### Métodos más usados")
    st.code(
        '''
texto = "  Hola, Python  "

texto.upper()          # "  HOLA, PYTHON  "
texto.lower()          # "  hola, python  "
texto.strip()          # "Hola, Python"  (quita espacios de los lados)
texto.replace("Hola", "Adiós")
texto.find("Python")   # Posición donde empieza (-1 si no está)''',
       language = "python",
    )
    st.markdown("##### Comprobar contenido")
    st.code(
        '''saludo = "Hola, Python"

print("Py" in saludo)              # True
print("Java" in saludo)            # False
print(saludo.startswith("Ho"))     # True: empieza por "Ho"
print(saludo.endswith("on"))       # True: termina en "on"
print(saludo.endswith("Hola"))     # False''',
        language="python",
    )

