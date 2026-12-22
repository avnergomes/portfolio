"""Case studies added in the 2027 content refresh. Imported by _generate_case_studies_2026.py.

Every number was checked against the delivered files of each project.
"""

CASES_2027 = [
    {
        "slug": "datageo-comando",
        "icon": "fa-satellite-dish",
        "gradient": "linear-gradient(135deg, #0f172a 0%, #0e7490 100%)",
        "accent": "#0e7490",
        "data_category": "geo bi",
        "period": "2026",
        "tech": ["MapLibre GL JS", "JavaScript", "Supabase (Postgres, RLS)", "Edge Functions", "pg_cron", "Python", "GitHub Actions"],
        "card_tech": ["MapLibre GL", "Supabase", "Python", "pg_cron", "GitHub Actions"],
        "title": {
            "en": "DataGeo Paraná - Comando: Situation Room for 399 Municipalities",
            "es": "DataGeo Paraná - Comando: Sala de Situación para 399 Municipios",
            "pt": "DataGeo Paraná - Comando: Sala de Situação para 399 Municípios",
        },
        "subtitle": {
            "en": "One operational map of Paraná with 88 data layers, near-real-time monitoring and a fact sheet for every municipality and regional office.",
            "es": "Un solo mapa operativo de Paraná con 88 capas de datos, monitoreo casi en tiempo real y una ficha para cada municipio y oficina regional.",
            "pt": "Um só mapa operacional do Paraná com 88 camadas de dados, monitoramento em tempo quase real e uma ficha para cada município e regional.",
        },
        "category": {"en": "Web GIS / Data Platform", "es": "Web GIS / Plataforma de Datos", "pt": "Web GIS / Plataforma de Dados"},
        "location": {"en": "Paraná, Brazil", "es": "Paraná, Brasil", "pt": "Paraná, Brasil"},
        "scale": {"en": "88 layers, 399 municipalities", "es": "88 capas, 399 municipios", "pt": "88 camadas, 399 municípios"},
        "overview": [
            {
                "en": "Planning teams in Paraná had the data they needed spread over dozens of public portals, each with its own keys, formats and update rhythm. Comando puts it on one screen: agriculture, environment, water, infrastructure, social programs and live monitoring, from fire hotspots and river levels to weather stations and landslide alerts.",
                "es": "Los equipos de planificación de Paraná tenían los datos que necesitaban repartidos en decenas de portales públicos, cada uno con sus claves, formatos y ritmo de actualización. Comando los reúne en una pantalla: agricultura, ambiente, agua, infraestructura, programas sociales y monitoreo en vivo, desde focos de calor y niveles de ríos hasta estaciones meteorológicas y alertas de deslizamiento.",
                "pt": "As equipes de planejamento do Paraná tinham os dados de que precisavam espalhados por dezenas de portais públicos, cada um com suas chaves, formatos e ritmo de atualização. O Comando reúne tudo numa tela: agropecuária, ambiente, água, infraestrutura, programas sociais e monitoramento ao vivo, de focos de calor e nível dos rios a estações de clima e alertas de deslizamento.",
            },
            {
                "en": "The map was the easy part. The work was in the data: coordinates with lost decimal separators, flipped signs and swapped latitude and longitude are checked against the municipality each record declares. Personal data stays behind login, with a signed LGPD consent and an access log.",
                "es": "El mapa fue la parte fácil. El trabajo estuvo en los datos: coordenadas con separadores decimales perdidos, signos invertidos y latitud y longitud cambiadas se verifican contra el municipio que declara cada registro. Los datos personales quedan detrás de un inicio de sesión, con consentimiento LGPD firmado y registro de acceso.",
                "pt": "O mapa foi a parte fácil. O trabalho esteve nos dados: coordenadas com separador decimal perdido, sinal invertido e latitude trocada com longitude são conferidas contra o município que cada registro declara. Dado pessoal fica atrás de login, com termo LGPD assinado e registro de acesso.",
            },
        ],
        "outcome": {
            "en": "The 23 regional offices of IDR-Paraná use it, together with the DataGeo Paraná dashboards, to study their territory and build their 2027 regional plans on data.",
            "es": "Las 23 oficinas regionales del IDR-Paraná lo usan, junto con los paneles de DataGeo Paraná, para estudiar su territorio y armar sus planes regionales 2027 con datos.",
            "pt": "As 23 regionais do IDR-Paraná o usam, junto com os painéis do DataGeo Paraná, para estudar o território e montar os Arranjos Regionais 2027 com base em dados.",
        },
        "kpis": [
            ("88", {"en": "Data layers", "es": "Capas de datos", "pt": "Camadas de dados"}),
            ("399", {"en": "Municipal fact sheets", "es": "Fichas municipales", "pt": "Fichas de município"}),
            ("23", {"en": "Regional offices", "es": "Oficinas regionales", "pt": "Regionais"}),
            ("539,477", {"en": "Active rural registry (CAR) properties", "es": "Inmuebles activos en el CAR", "pt": "Imóveis ativos no CAR"}),
        ],
        "method": [
            {
                "en": "Collect public sources with scheduled ETL functions and Python builders, and store them in Postgres with row-level security.",
                "es": "Recolectar fuentes públicas con funciones ETL programadas y generadores en Python, y guardarlas en Postgres con seguridad a nivel de fila.",
                "pt": "Coletar fontes públicas com funções de ETL agendadas e geradores em Python, e guardar em Postgres com segurança em nível de linha.",
            },
            {
                "en": "Normalise municipality keys and test every point against its declared municipality before it reaches the map.",
                "es": "Normalizar las claves de municipio y probar cada punto contra el municipio declarado antes de que llegue al mapa.",
                "pt": "Normalizar as chaves de município e testar cada ponto contra o município declarado antes de ele chegar ao mapa.",
            },
            {
                "en": "Move the map engine from CesiumJS to MapLibre GL JS.",
                "es": "Migrar el motor del mapa de CesiumJS a MapLibre GL JS.",
                "pt": "Migrar o motor do mapa de CesiumJS para MapLibre GL JS.",
            },
            {
                "en": "Separate personal data into private storage and hide it from external accounts.",
                "es": "Separar los datos personales en almacenamiento privado y ocultarlos a las cuentas externas.",
                "pt": "Separar o dado pessoal em armazenamento privado e escondê-lo das contas externas.",
            },
        ],
        "deliverables": [
            {"en": "Situation-room web map with login", "es": "Mapa web de sala de situación con inicio de sesión", "pt": "Mapa web de sala de situação com login"},
            {"en": "Fact sheets by municipality and regional office", "es": "Fichas por municipio y oficina regional", "pt": "Fichas por município e por regional"},
            {"en": "Scheduled data pipelines", "es": "Pipelines de datos programados", "pt": "Pipelines de dados agendados"},
        ],
        "limits": [
            {
                "en": "The interface is built on God's Eye View, an open-source project by Bilawal Sidhu (MIT). My work is the data layers, pipelines, access control and the map engine migration.",
                "es": "La interfaz se basa en God's Eye View, proyecto de código abierto de Bilawal Sidhu (MIT). Mi trabajo son las capas de datos, los pipelines, el control de acceso y la migración del motor del mapa.",
                "pt": "A interface parte do God's Eye View, projeto de código aberto de Bilawal Sidhu (MIT). Meu trabalho são as camadas de dados, os pipelines, o controle de acesso e a migração do motor do mapa.",
            },
            {"en": "Access requires an account.", "es": "El acceso requiere una cuenta.", "pt": "O acesso exige conta."},
        ],
        "card_desc": {
            "en": "Situation-room map of Paraná: 88 data layers, near-real-time monitoring and a fact sheet for each of the 399 municipalities, used by 23 regional offices to plan 2027.",
            "es": "Mapa de sala de situación de Paraná: 88 capas de datos, monitoreo casi en tiempo real y una ficha para cada uno de los 399 municipios, usado por 23 oficinas regionales para planificar 2027.",
            "pt": "Mapa de sala de situação do Paraná: 88 camadas de dados, monitoramento em tempo quase real e uma ficha para cada um dos 399 municípios, usado por 23 regionais para planejar 2027.",
        },
        "card_benefit": {
            "en": "Dozens of public portals on one screen, with personal data protected by design.",
            "es": "Decenas de portales públicos en una pantalla, con los datos personales protegidos desde el diseño.",
            "pt": "Dezenas de portais públicos numa tela só, com o dado pessoal protegido desde o desenho.",
        },
    },
    {
        "slug": "carbon-land-assessment",
        "icon": "fa-seedling",
        "gradient": "linear-gradient(135deg, #14532d 0%, #65a30d 100%)",
        "accent": "#4d7c0f",
        "data_category": "geo forest",
        "period": "2024",
        "tech": ["Python", "QGIS", "GeoPandas", "Sentinel-2 land cover", "National land-cover maps", "Building footprints"],
        "card_tech": ["Python", "QGIS", "Land cover", "Carbon", "Building footprints"],
        "title": {
            "en": "Land, Carbon and Population Assessment in Four Countries",
            "es": "Evaluación de Tierra, Carbono y Población en Cuatro Países",
            "pt": "Avaliação de Terra, Carbono e População em Quatro Países",
        },
        "subtitle": {
            "en": "Seven areas, 945,319 ha in Cambodia, Colombia, Laos and Mozambique, assessed for aDryada to size their forest restoration and carbon credit potential.",
            "es": "Siete áreas, 945.319 ha en Camboya, Colombia, Laos y Mozambique, evaluadas para aDryada para dimensionar su potencial de restauración forestal y créditos de carbono.",
            "pt": "Sete áreas, 945.319 ha no Camboja, na Colômbia, no Laos e em Moçambique, avaliadas para a aDryada para dimensionar o potencial de restauração florestal e de créditos de carbono.",
        },
        "category": {"en": "Carbon Credits / Restoration", "es": "Créditos de Carbono / Restauración", "pt": "Créditos de Carbono / Restauração"},
        "location": {"en": "Cambodia · Colombia · Laos · Mozambique", "es": "Camboya · Colombia · Laos · Mozambique", "pt": "Camboja · Colômbia · Laos · Moçambique"},
        "scale": {"en": "945,319 ha assessed", "es": "945.319 ha evaluadas", "pt": "945.319 ha avaliados"},
        "overview": [
            {
                "en": "aDryada develops large forest restoration projects. Before committing to a site, it needs to know what covers the land, how much carbon it holds and could hold, and who lives there. Between July and December 2024 I answered those three questions for seven areas, one report per area.",
                "es": "aDryada desarrolla grandes proyectos de restauración forestal. Antes de comprometerse con un sitio necesita saber qué cubre la tierra, cuánto carbono tiene y podría tener, y quién vive allí. Entre julio y diciembre de 2024 respondí esas tres preguntas para siete áreas, con un informe por área.",
                "pt": "A aDryada desenvolve grandes projetos de restauração florestal. Antes de se comprometer com uma área, precisa saber o que cobre a terra, quanto carbono ela tem e poderia ter, e quem vive ali. Entre julho e dezembro de 2024 respondi a essas três perguntas para sete áreas, com um relatório por área.",
            },
            {
                "en": "The areas range from 35,108 ha in Kampong Thom, Cambodia, to 335,385 ha in Niassa, Mozambique. Each one used the best land-cover source available for its country, from the Cambodian national map to 10 m Sentinel-2 land cover.",
                "es": "Las áreas van de 35.108 ha en Kampong Thom, Camboya, a 335.385 ha en Niassa, Mozambique. Cada una usó la mejor fuente de cobertura disponible para su país, desde el mapa nacional camboyano hasta la cobertura Sentinel-2 de 10 m.",
                "pt": "As áreas vão de 35.108 ha em Kampong Thom, no Camboja, a 335.385 ha em Niassa, em Moçambique. Cada uma usou a melhor fonte de cobertura disponível para o país, do mapa nacional cambojano à cobertura Sentinel-2 de 10 m.",
            },
        ],
        "outcome": {
            "en": "Seven sites in four countries described with the same three questions, so the client could compare them before spending on fieldwork.",
            "es": "Siete sitios en cuatro países descritos con las mismas tres preguntas, para que el cliente pudiera compararlos antes de gastar en trabajo de campo.",
            "pt": "Sete áreas em quatro países descritas com as mesmas três perguntas, para o cliente comparar antes de gastar com campo.",
        },
        "kpis": [
            ("945,319 ha", {"en": "Area assessed", "es": "Área evaluada", "pt": "Área avaliada"}),
            ("7", {"en": "Areas, one report each", "es": "Áreas, un informe por cada una", "pt": "Áreas, um relatório para cada"}),
            ("4", {"en": "Countries", "es": "Países", "pt": "Países"}),
            ("3", {"en": "Questions: land, carbon, people", "es": "Preguntas: tierra, carbono, personas", "pt": "Perguntas: terra, carbono, pessoas"}),
        ],
        "method": [
            {
                "en": "Measure land cover by class inside each boundary, using the best source for the country.",
                "es": "Medir la cobertura por clase dentro de cada límite, con la mejor fuente para el país.",
                "pt": "Medir a cobertura por classe dentro de cada limite, com a melhor fonte para o país.",
            },
            {
                "en": "Estimate current and potential carbon stock from area by class and literature values.",
                "es": "Estimar el stock de carbono actual y potencial a partir del área por clase y valores de la literatura.",
                "pt": "Estimar o estoque de carbono atual e potencial a partir da área por classe e de valores da literatura.",
            },
            {
                "en": "Count buildings by size and estimate resident population from household size.",
                "es": "Contar edificaciones por tamaño y estimar la población residente a partir del tamaño del hogar.",
                "pt": "Contar edificações por tamanho e estimar a população residente pelo tamanho médio do domicílio.",
            },
        ],
        "deliverables": [
            {"en": "Seven assessment reports with maps and tables", "es": "Siete informes de evaluación con mapas y tablas", "pt": "Sete relatórios de avaliação com mapas e tabelas"},
            {"en": "Boundaries and layers as GIS files", "es": "Límites y capas en archivos SIG", "pt": "Limites e camadas em arquivos SIG"},
        ],
        "limits": [
            {
                "en": "These are feasibility estimates of carbon stock. They are not issued credits, nor an audit by an accredited verification body.",
                "es": "Son estimaciones de viabilidad del stock de carbono. No son créditos emitidos ni una auditoría de un organismo de verificación acreditado.",
                "pt": "São estimativas de viabilidade do estoque de carbono. Não são créditos emitidos nem auditoria de um organismo de verificação acreditado.",
            },
            {
                "en": "Carbon came from literature values by class, without field plots.",
                "es": "El carbono salió de valores de la literatura por clase, sin parcelas de campo.",
                "pt": "O carbono veio de valores da literatura por classe, sem parcelas de campo.",
            },
        ],
        "card_desc": {
            "en": "945,319 ha in Cambodia, Colombia, Laos and Mozambique assessed for aDryada: land cover, current and potential carbon stock, and resident population for seven restoration sites.",
            "es": "945.319 ha en Camboya, Colombia, Laos y Mozambique evaluadas para aDryada: cobertura del suelo, stock de carbono actual y potencial y población residente en siete sitios de restauración.",
            "pt": "945.319 ha no Camboja, na Colômbia, no Laos e em Moçambique avaliados para a aDryada: cobertura da terra, estoque de carbono atual e potencial e população residente em sete áreas de restauração.",
        },
        "card_benefit": {
            "en": "Seven candidate sites compared on the same basis before any fieldwork.",
            "es": "Siete sitios candidatos comparados con la misma base antes de cualquier trabajo de campo.",
            "pt": "Sete áreas candidatas comparadas na mesma base antes de qualquer campo.",
        },
    },
    {
        "slug": "transit-corridor-parcels",
        "icon": "fa-train-subway",
        "gradient": "linear-gradient(135deg, #1e1b4b 0%, #4338ca 100%)",
        "accent": "#4338ca",
        "data_category": "geo",
        "period": "2026",
        "tech": ["Python", "GeoPandas", "GeoPackage", "Shapefile", "Excel", "QGIS"],
        "card_tech": ["Python", "GeoPandas", "Parcels", "QGIS"],
        "title": {
            "en": "Property Value Along a US Light Rail Corridor",
            "es": "Valor de la Propiedad a lo Largo de un Tren Ligero en EE. UU.",
            "pt": "Valor dos Imóveis ao Longo de um VLT nos EUA",
        },
        "subtitle": {
            "en": "Which parcels sit within half a mile of a proposed transit line, and how much taxable value they hold: 12,352 parcels and US$57.7 billion, with 20 automated checks.",
            "es": "Qué parcelas están a menos de media milla de una línea de transporte propuesta y cuánto valor imponible reúnen: 12.352 parcelas y US$57,7 mil millones, con 20 verificaciones automáticas.",
            "pt": "Quais lotes ficam a até meia milha de uma linha de transporte proposta e quanto valor tributável reúnem: 12.352 lotes e US$ 57,7 bilhões, com 20 checagens automáticas.",
        },
        "category": {"en": "Geospatial / Infrastructure", "es": "Geoespacial / Infraestructura", "pt": "Geoespacial / Infraestrutura"},
        "location": {"en": "United States", "es": "Estados Unidos", "pt": "Estados Unidos"},
        "scale": {"en": "12,352 parcels selected", "es": "12.352 parcelas seleccionadas", "pt": "12.352 lotes selecionados"},
        "overview": [
            {
                "en": "A consultancy studying how to fund a new light rail line needed the taxable value around the route. The county has 638,577 parcel polygons, and the values lived in a separate address table with more than a million rows.",
                "es": "Una consultora que estudiaba cómo financiar una nueva línea de tren ligero necesitaba el valor imponible alrededor de la ruta. El condado tiene 638.577 polígonos de parcelas, y los valores estaban en otra tabla de direcciones con más de un millón de filas.",
                "pt": "Uma consultoria que estudava como financiar uma nova linha de VLT precisava do valor tributável ao redor do traçado. O condado tem 638.577 polígonos de lotes, e os valores estavam em outra tabela de endereços, com mais de um milhão de linhas.",
            },
            {
                "en": "Two details decided the result. The client's preferred route was not the one labelled as preferred in the data, so segments were selected by ID. And the parcel key had lost its leading zeros in Excel, which would have broken the join in silence.",
                "es": "Dos detalles decidieron el resultado. La ruta preferida del cliente no era la marcada como preferida en los datos, así que los tramos se eligieron por ID. Y la clave de parcela había perdido los ceros iniciales en Excel, lo que habría roto la unión en silencio.",
                "pt": "Dois detalhes decidiram o resultado. O traçado preferido do cliente não era o marcado como preferido nos dados, então os trechos foram escolhidos por ID. E a chave do lote tinha perdido os zeros à esquerda no Excel, o que quebraria a junção em silêncio.",
            },
        ],
        "outcome": {
            "en": "The inner quarter mile holds 36% of the parcels and 62% of the taxable value: the value sits close to the line.",
            "es": "El cuarto de milla interior reúne el 36% de las parcelas y el 62% del valor imponible: el valor está cerca de la línea.",
            "pt": "O quarto de milha interno reúne 36% dos lotes e 62% do valor tributável: o valor está perto da linha.",
        },
        "kpis": [
            ("12,352", {"en": "Parcels within half a mile", "es": "Parcelas a media milla", "pt": "Lotes a até meia milha"}),
            ("US$57.7B", {"en": "Taxable value", "es": "Valor imponible", "pt": "Valor tributável"}),
            ("99.8%", {"en": "Match rate in the join", "es": "Tasa de coincidencia en la unión", "pt": "Taxa de casamento na junção"}),
            ("20 / 20", {"en": "Automated checks passed", "es": "Verificaciones automáticas aprobadas", "pt": "Checagens automáticas aprovadas"}),
        ],
        "method": [
            {
                "en": "Assemble the route from four segments by ID and buffer it in the native survey-foot projection.",
                "es": "Armar la ruta con cuatro tramos por ID y trazar el buffer en la proyección nativa en pies.",
                "pt": "Montar o traçado com quatro trechos por ID e gerar o buffer na projeção nativa, em pés.",
            },
            {
                "en": "Rebuild the 10-digit parcel key and join 626,409 unique records to the polygons.",
                "es": "Reconstruir la clave de parcela de 10 dígitos y unir 626.409 registros únicos a los polígonos.",
                "pt": "Reconstruir a chave de 10 dígitos do lote e juntar 626.409 registros únicos aos polígonos.",
            },
            {
                "en": "Tag each parcel with the station areas it falls in, at half-mile radius around nine stations.",
                "es": "Etiquetar cada parcela con las áreas de estación en que cae, a media milla de nueve estaciones.",
                "pt": "Marcar cada lote com as áreas de estação em que ele cai, num raio de meia milha de nove estações.",
            },
        ],
        "deliverables": [
            {"en": "GeoPackage, shapefile and Excel with all original columns", "es": "GeoPackage, shapefile y Excel con todas las columnas originales", "pt": "GeoPackage, shapefile e Excel com todas as colunas originais"},
            {"en": "Methodology note, with taxable and appraised value explained", "es": "Nota metodológica que explica valor imponible y valor tasado", "pt": "Nota metodológica que explica valor tributável e valor de avaliação"},
        ],
        "limits": [
            {
                "en": "Taxable value is the tax base, not the tax paid. The 29 unmatched parcels were kept and flagged.",
                "es": "El valor imponible es la base del impuesto, no el impuesto pagado. Las 29 parcelas sin coincidencia se mantuvieron y se señalaron.",
                "pt": "Valor tributável é a base do imposto, não o imposto pago. Os 29 lotes sem correspondência foram mantidos e sinalizados.",
            },
        ],
        "card_desc": {
            "en": "12,352 parcels and US$57.7 billion in taxable value within half a mile of a proposed US light rail line, with a 99.8% match rate and 20 of 20 automated checks passed.",
            "es": "12.352 parcelas y US$57,7 mil millones en valor imponible a menos de media milla de un tren ligero propuesto en EE. UU., con 99,8% de coincidencia y 20 de 20 verificaciones aprobadas.",
            "pt": "12.352 lotes e US$ 57,7 bilhões em valor tributável a até meia milha de um VLT proposto nos EUA, com 99,8% de casamento e 20 de 20 checagens aprovadas.",
        },
        "card_benefit": {
            "en": "A funding study built on a parcel base that can be audited row by row.",
            "es": "Un estudio de financiamiento sobre una base de parcelas auditable fila por fila.",
            "pt": "Um estudo de financiamento sobre uma base de lotes auditável linha a linha.",
        },
    },
    {
        "slug": "corridor-impervious-surface",
        "icon": "fa-road",
        "gradient": "linear-gradient(135deg, #1c1917 0%, #b45309 100%)",
        "accent": "#b45309",
        "data_category": "geo",
        "period": "2026",
        "tech": ["Python", "rasterio", "rasterstats", "GeoPandas", "NLCD Fractional Impervious Surface", "matplotlib", "Plotly"],
        "card_tech": ["Python", "rasterio", "GeoPandas", "NLCD"],
        "title": {
            "en": "Impervious Surface Along Six Virginia Highway Corridors",
            "es": "Superficie Impermeable en Seis Corredores Viales de Virginia",
            "pt": "Superfície Impermeável em Seis Corredores Rodoviários da Virgínia",
        },
        "subtitle": {
            "en": "A pipeline that measures how much paved and built surface grew along six highway corridors between 2011 and 2023, and that the client can rerun without me.",
            "es": "Un pipeline que mide cuánto creció la superficie pavimentada y construida en seis corredores viales entre 2011 y 2023, y que el cliente puede volver a ejecutar sin mí.",
            "pt": "Um pipeline que mede quanto cresceu a superfície pavimentada e construída em seis corredores rodoviários entre 2011 e 2023, e que o cliente consegue rodar de novo sem mim.",
        },
        "category": {"en": "Remote Sensing / Infrastructure", "es": "Teledetección / Infraestructura", "pt": "Sensoriamento Remoto / Infraestrutura"},
        "location": {"en": "Virginia, USA", "es": "Virginia, EE. UU.", "pt": "Virgínia, EUA"},
        "scale": {"en": "6 corridors, 2011 to 2023", "es": "6 corredores, 2011 a 2023", "pt": "6 corredores, 2011 a 2023"},
        "overview": [
            {
                "en": "Impervious surface drives runoff, and it changes when a highway is widened and the land around it develops. The client needed the same measurement for six corridors, each with its own dates and milepost limits.",
                "es": "La superficie impermeable determina la escorrentía, y cambia cuando se amplía una carretera y se urbaniza su entorno. El cliente necesitaba la misma medición en seis corredores, cada uno con sus fechas y límites de kilometraje.",
                "pt": "A superfície impermeável determina o escoamento da chuva, e muda quando uma rodovia é ampliada e o entorno se urbaniza. O cliente precisava da mesma medição em seis corredores, cada um com suas datas e limites de quilometragem.",
            },
            {
                "en": "Instead of six manual analyses, I wrote one pipeline with the corridor name as its only parameter. Same input, same output, and a runbook explains each step to whoever runs it next.",
                "es": "En lugar de seis análisis manuales, escribí un solo pipeline con el nombre del corredor como único parámetro. Misma entrada, misma salida, y un manual explica cada paso a quien lo ejecute después.",
                "pt": "Em vez de seis análises manuais, escrevi um pipeline só, com o nome do corredor como único parâmetro. Mesma entrada, mesma saída, e um manual explica cada passo para quem rodar depois.",
            },
        ],
        "outcome": {
            "en": "Adding a corridor or a year means editing one configuration file.",
            "es": "Agregar un corredor o un año significa editar un solo archivo de configuración.",
            "pt": "Incluir um corredor ou um ano significa editar um único arquivo de configuração.",
        },
        "kpis": [
            ("6", {"en": "Highway corridors", "es": "Corredores viales", "pt": "Corredores rodoviários"}),
            ("2011-2023", {"en": "Period covered", "es": "Período cubierto", "pt": "Período coberto"}),
            ("7", {"en": "Automated steps", "es": "Pasos automatizados", "pt": "Etapas automatizadas"}),
            ("3", {"en": "Outputs per corridor", "es": "Salidas por corredor", "pt": "Saídas por corredor"}),
        ],
        "method": [
            {
                "en": "Download the annual NLCD impervious surface rasters and filter each corridor by route and milepost.",
                "es": "Descargar los rásteres anuales de superficie impermeable del NLCD y filtrar cada corredor por ruta y kilometraje.",
                "pt": "Baixar os rasters anuais de superfície impermeável do NLCD e filtrar cada corredor por rota e quilometragem.",
            },
            {
                "en": "Build the corridor buffers and compute zonal statistics for each year.",
                "es": "Construir los buffers de los corredores y calcular estadísticas zonales por año.",
                "pt": "Gerar os buffers dos corredores e calcular as estatísticas zonais por ano.",
            },
            {
                "en": "Write the map book, the spreadsheet and the HTML report from the same results.",
                "es": "Generar el libro de mapas, la planilla y el informe HTML a partir de los mismos resultados.",
                "pt": "Gerar o caderno de mapas, a planilha e o relatório HTML a partir dos mesmos resultados.",
            },
        ],
        "deliverables": [
            {"en": "Map book (PDF), spreadsheet and HTML report per corridor", "es": "Libro de mapas (PDF), planilla e informe HTML por corredor", "pt": "Caderno de mapas (PDF), planilha e relatório HTML por corredor"},
            {"en": "Source code and runbook", "es": "Código fuente y manual de ejecución", "pt": "Código-fonte e manual de execução"},
        ],
        "limits": [
            {
                "en": "The source raster has 30 m pixels, so narrow features at the road edge are averaged.",
                "es": "El ráster de origen tiene píxeles de 30 m, por lo que los elementos estrechos al borde de la vía se promedian.",
                "pt": "O raster de origem tem pixels de 30 m, então feições estreitas na borda da pista entram na média.",
            },
        ],
        "card_desc": {
            "en": "One Python pipeline measuring impervious surface change along six Virginia highway corridors from 2011 to 2023, delivered with a runbook so the client can rerun it.",
            "es": "Un pipeline en Python que mide el cambio de superficie impermeable en seis corredores viales de Virginia de 2011 a 2023, entregado con un manual para que el cliente lo ejecute de nuevo.",
            "pt": "Um pipeline em Python que mede a mudança de superfície impermeável em seis corredores rodoviários da Virgínia de 2011 a 2023, entregue com manual para o cliente rodar de novo.",
        },
        "card_benefit": {
            "en": "Six studies from one codebase, with updates that do not depend on the author.",
            "es": "Seis estudios de una sola base de código, con actualizaciones que no dependen del autor.",
            "pt": "Seis estudos a partir de um só código, com atualizações que não dependem do autor.",
        },
    },
]
