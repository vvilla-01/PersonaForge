"""Optional regional name components for fictional profiles.

City keys select a regional pool. The lists are unweighted selections of
individual names, with no person-level records or linked family histories.
"""

# Brazil, IBGE Censos Demográficos 2010 and 2022, Nomes no Brasil.
# https://servicodados.ibge.gov.br/api/docs/nomes?versao=2
# https://censo2022.ibge.gov.br/nomes/
# Aggregate extracts used, in the same order:
# https://github.com/Borniotti/nomes-do-brasil/blob/bbeee8b7cfe12eec7dab0f308e893bc792deb23e/dados/ranking.csv
# https://github.com/lonaivdev-cell/nomes-ibge/blob/0a1697d6a365d59c1e8e2c65f92f945c5539f05d/dados_nomes/ranking_long.csv
#
# Birth-era proxy, not a city birth register. For each sex use the national
# 2010 census top 20 per birth decade for the 1960s/1970s or 1990s/2000s.
# These anchor the two sides of the 1985 split without assigning the whole
# 1980s to one side. Intersect with 2022 all-age names for the corresponding
# state of residence (São Paulo, 35, or Minas Gerais, 31). Keep 14 frequent
# names and six others with the highest state share relative to the other
# state. Restore familiar accents for display. Each tuple lists earlier and
# later women's names, followed by earlier and later men's names.
REGIONAL_FIRSTS = {
    "São Paulo": (
        "Ana Antônia Aparecida Cláudia Fátima Francisca Josefa Márcia Maria Marli "
        "Regina Rita Rosa Rosângela Sandra Sônia Sueli Tânia Tereza Vera",
        "Adriana Aline Amanda Ana Bruna Camila Cristiane Daiane Fabiana Fernanda "
        "Gabriela Juliana Letícia Márcia Maria Mariana Patrícia Priscila Tatiane Vanessa",
        "Antônio Benedito Carlos Cláudio Edson Francisco João Jorge José Luís "
        "Luiz Manoel Manuel Marcelo Marcos Mário Paulo Pedro Roberto Sérgio",
        "Anderson André Antônio Bruno Carlos Fábio Felipe Fernando Francisco Gabriel "
        "Guilherme João José Lucas Marcelo Marcos Paulo Pedro Rafael Rodrigo",
    ),
    "Belo Horizonte": (
        "Ana Aparecida Cláudia Lúcia Luzia Márcia Maria Marlene Marli Raimunda "
        "Regina Rita Rosa Rosângela Sandra Sônia Tânia Tereza Terezinha Vera",
        "Adriana Aline Amanda Ana Camila Carla Fernanda Gabriela Juliana Larissa "
        "Letícia Luana Luciana Márcia Maria Mariana Natália Patrícia Rafaela Simone",
        "Antônio Carlos Cláudio Edson Francisco Geraldo João Joaquim Jorge José "
        "Luís Luiz Manoel Marcelo Marcos Paulo Pedro Raimundo Roberto Sebastião",
        "Antônio Bruno Carlos Daniel Diego Gabriel Guilherme João José Leandro "
        "Leonardo Lucas Marcelo Márcio Marcos Mateus Paulo Pedro Rafael Tiago",
    ),
}


REGIONAL_FAMILIES = {
    # IBGE 2022 state surname tables cited above. From the first 250 ranks,
    # omit generational suffixes and ambiguous given-name tokens. Combine
    # 42 common surnames with 18 more prevalent locally relative to the other state.
    "São Paulo": (
        "Albuquerque Almeida Alves Andrade Araújo Barbosa Batista Bezerra Bueno "
        "Camargo Campos Cardoso Carvalho Cavalcante Costa Cruz Dias Feitosa "
        "Fernandes Ferrari Ferreira Freitas Godoy Góes Gomes Gonçalves Leme "
        "Lima Lira Lopes Marcondes Marques Martins Melo Mendes Moraes Moreira "
        "Moreno Nascimento Nunes Oliveira Paes Pedroso Pereira Pontes Ramos "
        "Reis Ribeiro Rocha Rodrigues Rosa Rossi Sanches Santana Santos Silva "
        "Soares Sousa Souza Vieira"
    ),
    "Belo Horizonte": (
        "Almeida Alvarenga Alves Andrade Araújo Avelar Barbosa Barcelos Batista "
        "Borges Caldeira Camargos Campos Cardoso Carvalho Coimbra Costa Cruz "
        "Dias Dutra Faria Fernandes Ferreira Fonseca Freitas Gomes Gonçalves "
        "Goulart Lima Lopes Marques Martins Meireles Melo Mendes Moreira "
        "Nascimento Nunes Oliveira Pena Pereira Pimenta Rabelo Ramos Reis "
        "Resende Rezende Ribeiro Rocha Rodrigues Rosa Santos Silva Soares "
        "Sousa Souza Teixeira Veloso Vieira Vilela"
    ),

    # Todd Cabrera Lucero, The Filipino Genealogy Project, published local
    # surname counts. These are independent compilations, not official PSA
    # statistics. Only single-word surnames are used. No regional first-name
    # cohorts are inferred from surnames or modern baby-name rankings.
    # https://www.filipinogenealogy.com/p/top-50-surnames-database.html
    # Metro Manila proxy from Makati, Quezon City and Pasay (2021). Coverage
    # does not isolate the City of Manila or any particular birth year.
    # https://www.filipinogenealogy.com/2021/02/top-50-surnames-of-makati-city.html
    # https://www.filipinogenealogy.com/2021/02/top-50-surnames-of-quezon-city.html
    # https://www.filipinogenealogy.com/2021/02/top-50-surnames-of-pasay-city.html
    "Manila": (
        "Castro Domingo Espiritu Ferrer Flores Francisco Garcia Gonzales Jimenez "
        "Lim Lopez Marquez Martinez Medina Miranda Morales Navarro Pascual "
        "Perez Ramirez Ramos Reyes Rivera Santos Soriano Tan Velasco"
    ),
    # Cebu City, 2015. The chart covers the city, not all of Central Visayas.
    # https://www.filipinogenealogy.com/2015/02/top-50-family-names-in-cebu-city.html
    "Cebu City": (
        "Abella Abellana Bacalso Bacus Baguio Cabahug Caballero Caballes "
        "Cabrera Canete Cortes Cuizon Fernandez Flores Go Lim Pepito Rosales "
        "Sanchez Solon Tan Uy Villamor Yap"
    ),
}
