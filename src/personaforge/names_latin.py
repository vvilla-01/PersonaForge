"""Offline, editorial selections of individual name components.

Each tuple contains earlier and later women's given names, earlier and later
men's given names, women's and men's middles, then family names. The split
at 1985 is a design choice for roughly 1961–1984 and 1985–2005. Overlap is
intentional. The references inform the selections, not sampling weights.
No person-level records or complete identities are stored.
"""

# Philippines: a maternal surname is a common middle-name convention.
# PSA Memorandum Circular 2020-28 explains the practice and its exceptions.
# https://psa.gov.ph/system/files/nccrvs/MC%2520NO.%25202020-28.pdf
# The PSA's 2022 birth summary gives examples of common surnames.
# https://psa.gov.ph/sites/default/files/infographics/1_Infographics_2022%20Most%20Common%20Baby%20Names_ONS-signed.pdf
_PH_FAMILIES = (
    "Garcia Reyes Ramos Mendoza Santos Cruz Bautista Aquino Flores Gonzales "
    "Villanueva Fernandez Castillo Lopez Perez Rivera Rodriguez Torres Santiago "
    "Morales Navarro Diaz Domingo Castro Mercado Francisco Soriano Agustin "
    "Salazar Valdez Velasco Manalo Lim Tan Sy Dizon Panganiban Macaraeg "
    "Magbanua Mangubat Abad Pascual Ocampo Rosales Tolentino Corpuz David "
    "Sison Marquez Padilla Miranda Salonga Angeles Manansala Espiritu Estrella "
    "Lacson Enriquez Serrano Cortez Valencia Fajardo Evangelista Macapagal"
)


POOLS = {
    # Mexico: a local 1970 study and a Mexico City series starting in 2000.
    # Older traditional names coexist with newer choices. Both sources are
    # local, so the selections extend beyond those places and sample years.
    # https://e-revista.unioeste.br/index.php/onomastica/es/article/view/30757
    # https://datos.cdmx.gob.mx/es/dataset/nombres-registrados-en-actas-del-registro-civil
    "Mexico": (
        "María Guadalupe Rosa Patricia Leticia Martha Carmen Verónica Teresa "
        "Silvia Alicia Margarita Ana Claudia Josefina Lourdes Laura Elizabeth "
        "Graciela Irene Angélica Beatriz Araceli Marcela Yolanda Gabriela "
        "Virginia Irma Adriana Esther Rocío Alejandra Blanca Susana Mónica",

        "Sofía Daniela Fernanda Andrea Karla Alejandra Gabriela Paola Fátima "
        "Ximena Valeria Brenda Jessica Lizbeth Diana Itzel Abigail Mariana "
        "Vanessa Karen Mayra Jazmín Guadalupe Montserrat Natalia Denisse "
        "Paulina Jocelyn Melissa Cristina Marisol Ana Esmeralda Miriam",

        "José Juan Jesús Miguel Francisco Antonio Manuel Luis Roberto Jorge "
        "Carlos Pedro Enrique Ricardo Rafael Javier Fernando Arturo Raúl "
        "Óscar Alfredo Mario Alejandro Martín Eduardo Sergio Rubén Armando "
        "Guillermo Salvador Ernesto Héctor Víctor Benjamín Ramón Gerardo",

        "Alejandro Luis Daniel José Jesús Diego Ángel Carlos Eduardo Jorge "
        "Fernando Kevin Miguel Iván Ricardo Javier César Israel David Marco "
        "Cristian Alexis Omar Alan Ernesto Emmanuel Alberto Uriel Sebastián "
        "Rodrigo Víctor Leonardo Brian Abraham Julio Sergio",

        "Guadalupe Isabel Elena Fernanda Alejandra María Beatriz Patricia "
        "Lourdes Teresa Paola Gabriela Cristina Elizabeth Victoria Lucía "
        "Cecilia Estefanía Sofía Valentina Margarita Itzel Carolina Abigail",

        "Antonio Ángel Luis Manuel Alejandro Alberto Eduardo Javier Enrique "
        "José Jesús Carlos Arturo Fernando Francisco David Daniel Miguel "
        "Gabriel Andrés Rafael Roberto Iván Armando Adrián Alonso",

        "Hernández García Martínez López González Pérez Rodríguez Sánchez "
        "Ramírez Cruz Flores Gómez Morales Vázquez Reyes Jiménez Torres Díaz "
        "Gutiérrez Ruiz Mendoza Aguilar Ortiz Moreno Castillo Romero Álvarez "
        "Méndez Chávez Rivera Juárez Ramos Domínguez Herrera Medina Castro "
        "Vargas Guzmán Velázquez Rojas Contreras Salazar Luna Guerrero Estrada "
        "Orozco Sandoval Pacheco Bautista Acosta Cárdenas Carrillo Zamora "
        "Santiago Cervantes Salinas Navarro Ibarra Castañeda Padilla Esquivel",
    ),

    # Colombia: the registry's 12-year table overlaps the early 2000s.
    # Its compound names inform second components. The 2019 table supplies
    # surname examples. The earlier cohort is an editorial selection.
    # https://www.registraduria.gov.co/Con-motivo-de-la-celebracion-del-Dia-del-Nino-la-Registraduria-presento-datos-y.html
    # https://www.registraduria.gov.co/Luciana-Santiago-Maria-Jose-y-Juan-Jose-los-nombres-mas-populares-en-2019.html
    "Colombia": (
        "María Luz Gloria Martha Sandra Claudia Patricia Ángela Adriana Olga "
        "Diana Liliana Ana Rosa Cecilia Consuelo Alba Beatriz Nelly Amparo "
        "Esperanza Leonor Stella Nancy Mónica Sonia Yolanda Fabiola Pilar "
        "Carmen Rocío Gladys Clara Rosalba Eliana",

        "Valentina Daniela Laura Paula Carolina Catalina Natalia Andrea "
        "Manuela Juliana Mariana Valeria Sofía Camila Luisa María Karen "
        "Diana Angie Tatiana Jessica Alejandra Sara Gabriela Isabella "
        "Lorena Viviana Lina Paola Ángela Marcela Dayana Yuliana Stefany",

        "Carlos José Luis Jorge Jaime Álvaro Óscar Francisco Fernando Hernando "
        "Jairo Fabio Jesús Juan Gustavo Ricardo Guillermo Alberto Eduardo Édgar "
        "Víctor Mauricio Mario Héctor Wilson Roberto Orlando César Armando "
        "Rafael Alexander Nelson Humberto Ómar",

        "Juan Andrés Santiago Sebastián Daniel David Camilo Felipe Nicolás "
        "Miguel Carlos Alejandro Diego Mateo Esteban Cristian Julián Sergio "
        "Luis José Jorge Manuel Jhon Kevin Samuel Mauricio Óscar Javier "
        "Wilmer Brayan Simón Gabriel Ricardo Leonardo",

        "Andrea Fernanda Camila Valentina Alejandra Sofía María Carolina "
        "Patricia Lorena Marcela Milena Lucía Elizabeth Isabel Paola Cristina "
        "Natalia Pilar Helena Catalina Juliana Gabriela Victoria Alexandra",

        "David Felipe Fernando Sebastián Camilo Andrés Pablo Carlos José "
        "Alberto Alejandro Eduardo Javier Mauricio Antonio Enrique Daniel "
        "Ángel Nicolás Manuel Alexander Esteban Santiago Ricardo Julián",

        "Rodríguez González Martínez García Pérez López Gómez Sánchez Ramírez "
        "Hernández Díaz Torres Rojas Moreno Vargas Jiménez Castro Ortiz Osorio "
        "Álvarez Gutiérrez Ruiz Quintero Suárez Parra Restrepo Cardona "
        "Giraldo Ospina Castaño Muñoz Henao Zapata Montoya Arango Jaramillo "
        "Valencia Escobar Herrera Morales Pineda Salazar Vásquez Arias "
        "Velásquez Cano Mosquera Córdoba Caicedo Murillo Rincón Duarte "
        "Bautista Correa Cárdenas Mejía Guerrero Castellanos Peña Ríos",
    ),

    # Spain: INE national birth-decade tables, particularly 1960s–1970s
    # and 1990s–2000s. Use familiar spellings with accents restored.
    # https://www.ine.es/daco/daco42/nombyapel/nombres_por_fecha.xlsx
    # https://www.ine.es/daco/daco42/nombyapel/apellidos_mas_frecuentes.xls
    "Spain": (
        "Isabel Josefa Carmen Francisca Antonia María Dolores Montserrat "
        "Mercedes Ana Manuela Concepción Rosario Pilar Margarita Inmaculada "
        "Yolanda Cristina Susana Teresa Nuria Marta Elena Mónica Raquel Sonia "
        "Silvia Laura Beatriz Eva Patricia Sandra Esther Alicia Rocío",

        "María Laura Cristina Marta Sara Andrea Ana Paula Alba Sandra "
        "Patricia Irene Lucía Raquel Elena Marina Rocío Beatriz Natalia "
        "Noelia Miriam Lorena Nerea Carmen Silvia Nuria Claudia Alicia Carla "
        "Ángela Julia Celia Sofía Ainhoa Inés Laia Aitana",

        "Antonio Manuel José Francisco Juan Jesús Rafael Fernando Pedro "
        "Carlos Ángel Miguel Javier Luis Ramón Enrique Jorge Vicente Joaquín "
        "Santiago Alberto Andrés Alfonso Eduardo Salvador Ricardo Roberto "
        "Emilio Jordi Agustín Julio Pablo David Diego Ignacio Óscar Sergio",

        "Alejandro Daniel David Javier Sergio Adrián Carlos Pablo Álvaro "
        "Antonio Iván Alberto Jorge Manuel Rubén Jesús Miguel Víctor Diego "
        "Cristian Francisco Raúl José Juan Marc Mario Marcos Iker Hugo "
        "Óscar Ignacio Guillermo Nicolás Gonzalo Lucas Aitor Héctor",

        "Carmen Isabel Pilar Ángeles Dolores Teresa María Cristina Victoria "
        "Elena Rosa Luisa Ana Laura Inés Beatriz Mercedes Antonia Belén "
        "Sofía Esther Lucía José Marta Rocío",

        "Antonio Manuel Jesús José Luis Ángel Javier Carlos Miguel Francisco "
        "Alberto Ramón Ignacio Andrés María Enrique Joaquín Pedro Pablo "
        "Vicente David Daniel Juan Fernando Eduardo",

        "García Rodríguez González Fernández López Martínez Sánchez Pérez "
        "Gómez Martín Jiménez Hernández Ruiz Díaz Moreno Muñoz Álvarez Romero "
        "Alonso Gutiérrez Navarro Torres Domínguez Vázquez Ramos Gil Ramírez "
        "Serrano Blanco Molina Morales Suárez Ortega Delgado Castro Ortiz "
        "Rubio Marín Sanz Iglesias Núñez Medina Garrido Cortés Castillo "
        "Santos Lozano Guerrero Cano Prieto Méndez Cruz Calvo Gallego Vidal "
        "León Márquez Peña Herrero Cabrera Flores Pascual",
    ),

    # Brazil: IBGE publishes first names by birth decade and census surname
    # aggregates. Portuguese spelling and accents are restored for display.
    # https://agenciadenoticias.ibge.gov.br/agencia-sala-de-imprensa/2013-agencia-de-noticias/releases/9552-um-brasil-de-marias-e-joses-ibge-apresenta-banco-de-nomes-com-base-no-censo-2010
    # https://educa.ibge.gov.br/criancas/brasil/2848-nosso-povo/23062-quais-sao-os-nomes-do-brasil.html
    "Brazil": (
        "Maria Ana Francisca Antônia Márcia Sandra Adriana Cláudia Lúcia "
        "Vera Regina Tânia Sônia Tereza Cristina Rosângela Patrícia Luciana "
        "Simone Carla Eliane Denise Rita Sueli Rosana Fátima Helena Roseli "
        "Aparecida Silvana Vânia Elaine Ângela Isabel Raquel Célia",

        "Ana Maria Juliana Fernanda Camila Aline Jéssica Amanda Mariana "
        "Bruna Letícia Gabriela Larissa Beatriz Vitória Rafaela Carolina "
        "Vanessa Natália Bianca Priscila Luana Daiane Renata Jaqueline "
        "Isabela Patrícia Sabrina Thaís Bárbara Eduarda Débora Milena",

        "José Antônio João Francisco Carlos Paulo Pedro Luiz Marcos Raimundo "
        "Manoel Roberto Jorge Geraldo Sebastião Sérgio Luís Fernando Marcelo "
        "Cláudio Wagner Ricardo Eduardo Márcio Gilberto Renato César "
        "Edson Reginaldo Joaquim Ronaldo André Rogério Alexandre Nelson",

        "Lucas Gabriel Matheus Pedro João Felipe Rafael Bruno Gustavo Thiago "
        "Vinícius Guilherme Leonardo Rodrigo Diego Henrique Eduardo Victor "
        "Marcelo Daniel André Fernando Douglas Leandro Carlos José Renato "
        "Fábio Paulo Caio Mateus Igor Marcos Ricardo Vítor",

        "Aparecida Cristina Regina Lúcia Maria Carolina Beatriz Vitória "
        "Luísa Fernanda Clara Júlia Eduarda Gabriela Paula Isabel Helena "
        "Cecília Teresa Alice Elisa Luana Fátima Sofia Letícia",

        "Carlos Henrique Augusto Antônio Paulo Roberto Luiz Francisco "
        "Fernando José Eduardo Gabriel André Vinícius Miguel Rafael Pedro "
        "Lucas César Guilherme Felipe Daniel Ricardo Alberto Leonardo",

        "Silva Santos Oliveira Souza Pereira Costa Ferreira Rodrigues Alves "
        "Lima Gomes Ribeiro Martins Carvalho Almeida Lopes Soares Fernandes "
        "Vieira Barbosa Rocha Dias Nascimento Andrade Moreira Nunes Marques "
        "Machado Mendes Freitas Cardoso Ramos Gonçalves Santana Araújo "
        "Teixeira Correia Castro Monteiro Pinto Moura Batista Cunha Barros "
        "Cavalcanti Farias Melo Campos Duarte Azevedo Brito Cavalcante Reis "
        "Moraes Assis Queiroz Coelho Xavier Sousa Tavares Torres Pires",
    ),

    # Philippines: single components drawn from traditions discussed by
    # Zorc and informed by NSO's 2000s first-name tables. The older cohort
    # is editorial. Both middle slots model the maternal surname convention.
    # https://zorc.net/RDZorc/publications/078%3DPhilippineNamingPractices.pdf
    # https://psa.gov.ph/system/files/quickstat/Second%2520Quarter%25202010.pdf
    "Philippines": (
        "Maria Teresita Lourdes Gloria Corazon Rosario Elena Erlinda Susan "
        "Carmen Imelda Virginia Josefina Linda Lorna Marilou Evelyn Edna "
        "Marilyn Elizabeth Luz Grace Rowena Jocelyn Vilma Leonora Rebecca "
        "Alicia Cecilia Cristina Marissa Marites Merlinda Rose",

        "Mary Angel Angelica Angela Nicole Jasmine Joy Rose Mae Camille "
        "Kristine Christine Princess Jennifer Michelle Jessa Rhea Janine "
        "Karen Catherine Sarah Alyssa Kimberly Vanessa April Rachel Joan "
        "Maricel Anne Abigail Diane Sheryl Jenny Grace Hannah",

        "Jose Antonio Manuel Roberto Ricardo Eduardo Mario Rolando Alfredo "
        "Ramon Fernando Danilo Ernesto Reynaldo Luis Francisco Rogelio "
        "Renato Edgardo Noel Alberto Nestor Wilfredo Dante Arturo Benjamin "
        "Elmer Rodolfo Rey Rommel Jun Arnel Cesar Joel Dennis",

        "John Mark Christian Joshua Paul Justin Justine Michael James "
        "Joseph Ryan Kevin Jeffrey Jonathan Jason Carlo Francis Raymond "
        "Jerome Angelo Patrick Anthony Marvin Bryan Vincent Daniel Joel "
        "Allan Kenneth Alvin Richard Adrian Christopher Ian Aaron",

        _PH_FAMILIES,
        _PH_FAMILIES,
        _PH_FAMILIES,
    ),
}


# Each city keys a wider area. Mix these components with the country pool.
# Mexico and Colombia use aggregate state or department surname rankings
# from Forebears. They describe regional prevalence, not birth records or
# city-specific probabilities. The selections include common names and
# names that rank higher locally than nationally. Accents are restored.
# For background on regional variation and migration in Mexico see Mateos,
# Papeles de Población 16(65), https://rppoblacion.uaemex.mx/article/view/8496
REGIONAL_FAMILIES = {
    # Jalisco. Padilla and Orozco are both in the state top 30.
    # https://forebears.io/mexico/jalisco/surnames
    # https://mexico.pueblosamerica.com/apellidos/jalisco
    "Guadalajara": (
        "González Navarro García Orozco Ramírez Gutiérrez Guzmán Padilla "
        "Hernández Muñoz Chávez López Álvarez Ramos Cervantes Rodríguez "
        "Sandoval Macías Barajas Ibarra Carrillo Becerra Márquez Robles "
        "Cárdenas Mora Ochoa Casillas Castellanos Romo Ávalos Plascencia "
        "Lomelí Aceves Esparza Villalobos"
    ),

    # Puebla state. Juárez and Rojas are in the first 20 in both tables.
    # https://forebears.io/mexico/puebla/surnames
    # https://mexico.pueblosamerica.com/apellidos/puebla
    "Puebla": (
        "Hernández Rojas García Flores Pérez Juárez Morales Cruz Sánchez "
        "Martínez Romero Méndez Luna Rosas Cortés Huerta Santos Cabrera "
        "Téllez Bonilla Fuentes Serrano Osorio Bravo Galindo Andrade "
        "Palacios Carrera Carmona Montiel Báez Montalvo Galicia Garrido "
        "Cuautle Arroyo"
    ),

    # Nuevo León. Garza ranks seventh in both tables. Villarreal, Treviño
    # and Cantú also rank well above their national positions.
    # https://forebears.io/mexico/nuevo-le%C3%B3n/surnames
    # https://mexico.pueblosamerica.com/apellidos/nuevo-leon
    "Monterrey": (
        "Martínez Garza Rodríguez Hernández Villarreal García Treviño "
        "González Cantú Castillo Salazar Torres Moreno Alvarado Silva "
        "Reyna Valdez Lozano Rangel Peña Coronado Mata Leal Salinas "
        "Cavazos Guerra Elizondo Gallegos Puente Dávila Alanís Tamez "
        "Guajardo Cerda Gámez Tovar"
    ),

    # Baja California, excluding Baja California Sur. Valenzuela and Meza
    # are in the state top 40. Cota and Osuna are in its top 100.
    # https://forebears.io/mexico/baja-california/surnames
    # https://mexico.pueblosamerica.com/apellidos/baja-california
    "Tijuana": (
        "García González López Ramírez Hernández Rodríguez Flores "
        "Gutiérrez Ruiz Castro Espinoza Valenzuela Soto Meza Valdez "
        "Sandoval Carrillo Núñez Beltrán Navarro Cárdenas Félix Ochoa "
        "Figueroa Zavala Quintero Cortez Cota Murillo Osuna Leyva "
        "Armenta Angulo Lizárraga Verdugo Gastélum"
    ),

    # Antioquia. Gómez, Giraldo, Marín, Alzate and Cardona also appear in
    # table 1 of a small local study. Its sample does not represent Medellín.
    # https://forebears.io/colombia/antioquia-department/surnames
    # https://revistabiomedica.org/index.php/biomedica/article/download/605/856/3847#page=4
    "Medellín": (
        "Gómez Restrepo García Zapata López Montoya Giraldo Ramírez "
        "Jaramillo Londoño Álvarez Marín Cardona Agudelo Correa Henao "
        "Bedoya Vélez Cano Arango Ospina Castaño Betancur Gallego "
        "Monsalve Alzate Serna Mesa Duque Uribe Gaviria Castrillón "
        "Taborda Zuluaga Posada Rendón"
    ),

    # Valle del Cauca, including the Pacific coast as well as Cali.
    # Valencia leads the department table. Caicedo, Angulo, Hurtado and
    # Riascos all rank in its top 30 and outside Colombia's top 50.
    # https://forebears.io/colombia/valle-del-cauca-department/surnames
    "Cali": (
        "Valencia López García Rodríguez Muñoz Gómez Ramírez Mosquera "
        "Caicedo Sánchez Ortiz Torres Angulo Giraldo Hurtado Marín Moreno "
        "Cardona Quintero Rojas Riascos Castillo Salazar Rivas Sinisterra "
        "Rentería Carabalí Rengifo Quiñones Rosero Garcés Viveros Paz "
        "Balanta Solarte Collazos"
    ),

    # INE annual census, 1 January 2025, first surname by province of birth,
    # Sevilla (41), column DR. This is the birth province, not residence,
    # Seville city alone, or all of Andalusia.
    # https://www.ine.es/daco/daco42/nombyapel/apellidos_mas_frecuentes.xls
    "Seville": (
        "García Fernández Rodríguez López González Jiménez Sánchez Pérez "
        "Romero Martín Gómez Moreno Ruiz Díaz Muñoz Domínguez Álvarez "
        "Vázquez Delgado Márquez Ramírez León Carmona Marín Guerrero "
        "Hidalgo Benítez Ortega Aguilar Reyes Vargas Montero Román "
        "Gallardo Vega Serrano"
    ),
}


# INE, annual census on 1 January 2025. Twenty names by sex per birth decade
# for people born in Seville province (41), sheets 8–12, column DR.
# Compound names remain together. Diacritics restored for display.
# https://www.ine.es/daco/daco42/nombyapel/nombres_por_fecha.xlsx
SEVILLE = {
    (1960, "Man"): (
        "Antonio", "Fernando", "Francisco", "Francisco Javier",
        "Francisco José", "Jesús", "Joaquín", "José",
        "José Antonio", "José Luis", "José Manuel", "José María",
        "Juan", "Juan Antonio", "Juan Carlos", "Juan Manuel",
        "Manuel", "Miguel", "Miguel Ángel", "Rafael",
    ),
    (1960, "Woman"): (
        "Ana", "Ana María", "Antonia", "Carmen",
        "Concepción", "Dolores", "Encarnación", "Francisca",
        "Isabel", "Josefa", "Manuela", "María",
        "María Carmen", "María Dolores", "María Isabel", "María José",
        "María Luisa", "María Ángeles", "Mercedes", "Rosario",
    ),
    (1970, "Man"): (
        "Antonio", "David", "Fernando", "Francisco",
        "Francisco Javier", "Francisco José", "Jesús", "José",
        "José Antonio", "José Luis", "José Manuel", "José María",
        "Juan", "Juan Antonio", "Juan Carlos", "Juan Manuel",
        "Manuel", "Miguel Ángel", "Rafael", "Sergio",
    ),
    (1970, "Woman"): (
        "Ana María", "Carmen", "Dolores", "Eva María",
        "Inmaculada", "Isabel", "Manuela", "María Carmen",
        "María Dolores", "María Isabel", "María José", "María Mar",
        "María Pilar", "María Rocío", "María Ángeles", "Raquel",
        "Rocío", "Rosa María", "Rosario", "Yolanda",
    ),
    (1980, "Man"): (
        "Alejandro", "Antonio", "Daniel", "David",
        "Francisco", "Francisco Javier", "Francisco José", "Javier",
        "Jesús", "José", "José Antonio", "José Luis",
        "José Manuel", "José María", "Juan Manuel", "Manuel",
        "Miguel Ángel", "Rafael", "Sergio", "Álvaro",
    ),
    (1980, "Woman"): (
        "Ana", "Ana María", "Beatriz", "Cristina",
        "Inmaculada", "Isabel María", "Laura", "Marta",
        "María", "María Carmen", "María Dolores", "María José",
        "María Rocío", "María Ángeles", "Patricia", "Rocío",
        "Sandra", "Sara", "Vanesa", "Verónica",
    ),
    (1990, "Man"): (
        "Adrián", "Alberto", "Alejandro", "Antonio",
        "Carlos", "Daniel", "David", "Francisco",
        "Francisco Javier", "Francisco José", "Javier", "Jesús",
        "José Antonio", "José Manuel", "Manuel", "Miguel Ángel",
        "Pablo", "Rafael", "Sergio", "Álvaro",
    ),
    (1990, "Woman"): (
        "Alba", "Ana", "Ana María", "Andrea",
        "Carmen", "Cristina", "Elena", "Irene",
        "Laura", "Lucía", "Marina", "Marta",
        "María", "María Carmen", "María José", "Patricia",
        "Paula", "Rocío", "Sara", "Ángela",
    ),
    (2000, "Man"): (
        "Adrián", "Alejandro", "Antonio", "Carlos",
        "Daniel", "David", "Francisco Javier", "Gonzalo",
        "Iván", "Javier", "Jesús", "José Antonio",
        "José Manuel", "Juan", "Manuel", "Miguel",
        "Pablo", "Rafael", "Sergio", "Álvaro",
    ),
    (2000, "Woman"): (
        "Alba", "Ana", "Andrea", "Carmen",
        "Claudia", "Cristina", "Elena", "Irene",
        "Julia", "Laura", "Lucía", "Marina",
        "Marta", "María", "Natalia", "Nerea",
        "Paula", "Rocío", "Sara", "Ángela",
    ),
}

# Curated combinations, including regional Colombian usage of Luz Marina.
# https://www.registraduria.gov.co/Con-ocasion-del-Dia-Internacional-de-la-Mujer-que-se-celebra-hoy-viernes-la.html
# https://cuentame.inegi.org.mx/poblacion/natalidad.aspx
# https://www.registraduria.gov.co/Luciana-Santiago-Maria-Jose-y-Juan-Jose-los-nombres-mas-populares-en-2019.html
COMPOUNDS = {
    "Colombia": (
        ("Luz Marina", "Sandra Milena", "Claudia Patricia", "Diana Patricia", "Ana María"),
        ("Laura Sofía", "María Camila", "María José", "Luisa Fernanda", "Paula Andrea"),
        ("Juan Carlos", "José Luis", "Luis Fernando", "Carlos Alberto", "Jorge Enrique"),
        ("Juan David", "Juan Sebastián", "Juan Pablo", "Andrés Felipe", "Juan Camilo"),
    ),
    "Mexico": (
        ("María Guadalupe", "Ana María", "Rosa María", "María Elena", "María Teresa"),
        ("María Fernanda", "Ana Sofía", "María José", "Ana Karen", "Ana Paola"),
        ("José Luis", "Juan Carlos", "José Antonio", "Miguel Ángel", "José Manuel"),
        ("Luis Ángel", "Carlos Eduardo", "José Eduardo", "Luis Fernando", "Diego Alejandro"),
    ),
    "Brazil": (
        ("Maria Aparecida", "Maria Helena", "Ana Lúcia", "Maria José", "Ana Paula"),
        ("Ana Paula", "Ana Carolina", "Maria Eduarda", "Ana Clara", "Ana Luísa"),
        ("José Carlos", "Carlos Alberto", "Luiz Antônio", "Paulo César", "João Batista"),
        ("João Pedro", "Pedro Henrique", "João Paulo", "Luiz Felipe", "João Victor"),
    ),
}
