import pandas as pd

def cargar_datos(ruta_archivo):
    """
    Lee el dataset de e-shop clothing 2008.
    Argumentos: ruta_archivo (str)
    Retorna: DataFrame de pandas
    """
    try:
        # Nota: Ajustar el separador (sep) según el formato real del archivo (pueden ser espacios o comas)
        df = pd.read_csv(ruta_archivo, sep=';')
        print("Datos cargados exitosamente.")
        return df
    except Exception as e:
        print(f"Error al cargar el archivo: {e}")
        return None


##-------------------------------------##
#Responsable de la estructura, limpieza y legibilidad de los datos básicos. 
def get_country_name(df): 
    """Mapea códigos numéricos a nombres de países según el diccionario.""" 
    mapping = {1: "Australia", 2: "Austria", 3: "Belgium", 12: "unidentified",  
               29: "Poland", 41: "United Kingdom", 42: "USA", 44: "com"} 
    # Se recomienda completar el diccionario con los 47 códigos del archivo  
    df['COUNTRY_NAME'] = df['COUNTRY'].map(mapping) 
    return df 

def clean_currency_data(df): 
    """Valida que los precios sean positivos y no nulos.""" 
    df = df.dropna(subset=['PRICE']) 
    df = df[df['PRICE'] > 0] 
    return df 

def segment_by_period(df, mes_inicio, mes_fin): 
    """Filtra el DataFrame por el rango de meses (4-8).""" 
    return df[(df['MONTH'] >= mes_inicio) & (df['MONTH'] <= mes_fin)]
##----------------------------------------##    

def calculate_conversion_rate(df):
    if df is None: return None
    
    sale_clicks = len(df[df['page 1 (main category)'] == 4])
    regular_clicks = len(df[df['page 1 (main category)'] != 4])
    
    ratio = sale_clicks / regular_clicks if regular_clicks > 0 else 0
    
    return {
        'Clics en Sale (Cat 4)': sale_clicks,
        'Clics Temporada Regular': regular_clicks,
        'Ratio (Sale / Regular)': round(ratio, 4)
    }

def analyze_price_elasticity(df):
    if df is None: return None
    
    expensive_clicks = len(df[df['price 2'] == 1])
    average_cheaper_clicks = len(df[df['price 2'] == 2])
    
    return {
        'Clics en productos más caros (Price 2=1)': expensive_clicks,
        'Clics en promedio/baratos (Price 2=2)': average_cheaper_clicks
    }

def identify_session_depth(df):
    if df is None: return None
    
    session_depth = df.groupby('session ID')['order'].max().sort_values(ascending=False)
    
    return session_depth.reset_index().rename(columns={'order': 'Total Clicks'}).head(10)

def color_popularity_by_category(df):
    if df is None: return None
    
    cat_map = {1: 'trousers', 2: 'skirts', 3: 'blouses'}
    color_map = {
        1: 'beige', 2: 'black', 3: 'blue', 4: 'brown', 5: 'burgundy', 
        6: 'gray', 7: 'green', 8: 'navy blue', 9: 'of many colors', 
        10: 'olive', 11: 'pink', 12: 'red', 13: 'violet', 14: 'white'
    }
    
    df_filtered = df[df['page 1 (main category)'].isin([1, 2, 3])]
    
    popular_colors = df_filtered.groupby('page 1 (main category)')['colour'].apply(
        lambda x: x.mode()[0]
    ).reset_index()
    
    popular_colors['Category'] = popular_colors['page 1 (main category)'].map(cat_map)
    popular_colors['Most_Popular_Color'] = popular_colors['colour'].map(color_map)
    
    return popular_colors[['Category', 'Most_Popular_Color']]