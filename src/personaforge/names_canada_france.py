"""Birth-decade reference sets. Each entry contains given names only.

France: INSEE, Fichier des prénoms 1900–2025, departments 44 and 69.
https://www.insee.fr/fr/statistiques/8595130
Canada: Ontario is a proxy for English-language cohorts, not province-level
estimates for Alberta and British Columbia. Contains information licensed
under the Open Government Licence – Ontario.
https://data.ontario.ca/dataset/ontario-top-baby-names-female
https://data.ontario.ca/dataset/ontario-top-baby-names-male
https://www.ontario.ca/page/open-government-licence-ontario
Québec: Retraite Québec, Banque de prénoms, 1980–2025, CC BY.
https://www.donneesquebec.ca/recherche/dataset/banque-de-prenoms-filles
https://www.donneesquebec.ca/recherche/dataset/banque-de-prenoms-garcons
https://www.donneesquebec.ca/licence/#cc-by

Adapted December 2026. Totals grouped into decades ending in 2005.
Selections are alphabetized, with spelling, accents and hyphens normalized.
Pre-1980 Québec sets are editorial selections, outside the registry period.
"""

COHORTS = {
    ('Ontario', 1960, 'Man'): (
        "Andrew Anthony Bradley Brian Bruce Charles Christopher Craig Daniel David "
        "Donald Douglas Edward Gary George Gerald Glenn Gordon Gregory Ian James Jeffrey John "
        "Joseph Kenneth Kevin Mark Michael Patrick Paul Peter Raymond Richard Robert Ronald "
        "Scott Shawn Stephen Steven Terry Thomas Timothy Todd Wayne William"
    ),
    ('Ontario', 1960, 'Woman'): (
        "Angela Barbara Brenda Carol Catherine Cheryl Christine Cynthia Deborah Diane Donna "
        "Elizabeth Heather Jacqueline Janet Janice Jennifer Joanne Julie Karen Kathleen Kelly "
        "Kimberley Kimberly Laura Laurie Linda Lisa Lori Margaret Maria Marie Mary Michele "
        "Michelle Nancy Pamela Patricia Sandra Sharon Shelley Susan Tammy Tracey Tracy Wendy"
    ),
    ('Ontario', 1970, 'Man'): (
        "Aaron Adam Andrew Anthony Bradley Brian Christopher Craig Daniel David Derek Donald "
        "Eric Gregory Ian James Jamie Jason Jeffery Jeffrey Jeremy John Jonathan Joseph "
        "Kenneth Kevin Mark Matthew Michael Patrick Paul Peter Richard Robert Ronald Ryan "
        "Scott Sean Shawn Stephen Steven Thomas Timothy Todd Trevor William"
    ),
    ('Ontario', 1970, 'Woman'): (
        "Amanda Amy Andrea Angela Carrie Catherine Cheryl Christina Christine Elizabeth Erin "
        "Heather Jennifer Jessica Julie Karen Katherine Kelly Kimberley Kimberly Laura Lisa "
        "Lori Maria Marie Mary Melanie Melissa Michelle Nancy Natalie Nicole Patricia Rebecca "
        "Sandra Sarah Shannon Stacey Stephanie Susan Tammy Tanya Tara Tina Tracy Wendy"
    ),
    ('Ontario', 1980, 'Man'): (
        "Aaron Adam Alexander Andrew Anthony Benjamin Bradley Brandon Brian Christopher "
        "Daniel David Derek Eric Gregory James Jason Jeffrey Jeremy John Jonathan Jordan "
        "Joseph Joshua Justin Kevin Kyle Mark Matthew Michael Nicholas Patrick Paul Peter "
        "Richard Robert Ryan Scott Sean Shawn Stephen Steven Thomas Timothy Tyler William"
    ),
    ('Ontario', 1980, 'Woman'): (
        "Alexandra Amanda Amy Andrea Angela Ashley Brittany Christina Christine Courtney "
        "Crystal Danielle Elizabeth Emily Erin Heather Jennifer Jessica Julie Katherine Kelly "
        "Kimberly Kristen Laura Lauren Lindsay Lisa Marie Megan Melanie Melissa Michelle "
        "Natalie Natasha Nicole Rachel Rebecca Samantha Sara Sarah Shannon Stephanie Tara "
        "Tiffany Vanessa Victoria"
    ),
    ('Ontario', 1990, 'Man'): (
        "Aaron Adam Alexander Andrew Anthony Austin Benjamin Bradley Brandon Cameron "
        "Christopher Cody Connor Daniel David Dylan Eric Jacob James Jason Jesse John "
        "Jonathan Jordan Joseph Joshua Justin Kevin Kyle Mark Matthew Michael Mitchell Nathan "
        "Nicholas Patrick Robert Ryan Samuel Scott Sean Steven Thomas Tyler William Zachary"
    ),
    ('Ontario', 1990, 'Woman'): (
        "Alexandra Alyssa Amanda Amber Amy Ashley Brittany Cassandra Chelsea Christina "
        "Courtney Danielle Elizabeth Emily Emma Erin Hannah Jenna Jennifer Jessica Julia "
        "Kaitlyn Katherine Kayla Kelsey Laura Lauren Madison Marie Megan Melissa Michelle "
        "Natalie Natasha Nicole Olivia Rachel Rebecca Samantha Sara Sarah Shannon Stephanie "
        "Taylor Vanessa Victoria"
    ),
    ('Ontario', 2000, 'Man'): (
        "Adam Aidan Alexander Andrew Anthony Austin Benjamin Brandon Cameron Christian "
        "Christopher Cole Connor Daniel David Dylan Eric Ethan Evan Jack Jacob James John "
        "Jonathan Jordan Joseph Joshua Justin Kevin Kyle Liam Logan Lucas Matthew Michael "
        "Nathan Nicholas Noah Owen Robert Ryan Samuel Thomas Tyler William Zachary"
    ),
    ('Ontario', 2000, 'Woman'): (
        "Abigail Alexandra Alexis Alyssa Amanda Anna Ashley Ava Avery Brianna Brooke Chloe "
        "Elizabeth Ella Emily Emma Grace Hailey Hannah Isabella Jasmine Jenna Jessica Julia "
        "Kaitlyn Kayla Lauren Mackenzie Madison Maya Megan Natalie Nicole Olivia Paige Rachel "
        "Rebecca Samantha Sara Sarah Sophia Sophie Sydney Taylor Vanessa Victoria"
    ),
    ('Lyon', 1960, 'Man'): (
        "Alain André Bernard Bruno Christian Christophe Daniel David Denis Didier Dominique "
        "Emmanuel Fabrice Franck François Frédéric Gilles Guy Gérard Hervé Jacques Jean "
        "Jean-François Jean-Luc Jean-Marc Jean-Michel Jean-Pierre Laurent Lionel Marc Michel "
        "Nicolas Olivier Pascal Patrice Patrick Philippe Pierre Richard Serge Stéphane "
        "Thierry Vincent Xavier Yves Éric"
    ),
    ('Lyon', 1960, 'Woman'): (
        "Agnès Anne Annick Annie Brigitte Béatrice Carole Catherine Chantal Christine Claire "
        "Corinne Cécile Dominique Evelyne Fabienne Florence Françoise Frédérique Ghislaine "
        "Hélène Isabelle Jocelyne Joëlle Laurence Maria Marie Marie-Christine Martine "
        "Mireille Monique Muriel Murielle Myriam Nadia Nadine Nathalie Nicole Pascale "
        "Patricia Sandrine Sophie Sylvie Valérie Véronique Élisabeth"
    ),
    ('Lyon', 1970, 'Man'): (
        "Alexandre Arnaud Bruno Christophe Cyril Cédric Damien David Denis Didier Emmanuel "
        "Fabien Fabrice Franck François Frédéric Gilles Gregory Guillaume Hervé Jean Julien "
        "Jérôme Karim Laurent Lionel Ludovic Marc Michael Michel Nicolas Olivier Pascal "
        "Patrice Patrick Philippe Pierre Raphaël Stéphane Sylvain Sébastien Thierry Vincent "
        "Xavier Yann Éric"
    ),
    ('Lyon', 1970, 'Woman'): (
        "Agnès Alexandra Anne Audrey Aurélie Béatrice Carine Carole Caroline Catherine "
        "Christelle Christine Claire Corinne Cécile Céline Delphine Emmanuelle Estelle "
        "Fabienne Florence Gaelle Geraldine Isabelle Karine Laetitia Laure Laurence Magali "
        "Marie Muriel Myriam Nadia Nathalie Patricia Sabrina Sandra Sandrine Severine Sonia "
        "Sophie Stéphanie Sylvie Valérie Virginie Véronique"
    ),
    ('Lyon', 1980, 'Man'): (
        "Adrien Alexandre Anthony Arnaud Aurélien Benjamin Benoît Christophe Clément Cyril "
        "Cédric Damien David Fabien Florent Florian Franck François Frédéric Gregory "
        "Guillaume Jean Jonathan Julien Jérémy Jérôme Kévin Laurent Loïc Ludovic Mathieu "
        "Matthieu Maxime Michael Mickaël Mohamed Nicolas Olivier Pierre Romain Rémi Stéphane "
        "Sylvain Sébastien Thomas Vincent"
    ),
    ('Lyon', 1980, 'Woman'): (
        "Alexandra Amandine Amélie Anaïs Angelique Anne Audrey Aurélie Camille Caroline "
        "Charlotte Christelle Cindy Claire Cécile Céline Delphine Fanny Florence Isabelle "
        "Jennifer Jessica Julie Laetitia Laura Laure Lucie Magali Marie Marine Marion Maud "
        "Mélanie Nathalie Pauline Sabrina Sandra Sandrine Sarah Sonia Sophie Stéphanie "
        "Vanessa Virginie Élodie Émilie"
    ),
    ('Lyon', 1990, 'Man'): (
        "Adrien Alexandre Alexis Anthony Antoine Arnaud Arthur Axel Baptiste Bastien Benjamin "
        "Clément Corentin Damien David Dylan Florian Guillaume Hugo Jonathan Jordan Julien "
        "Jérémy Kévin Louis Loïc Lucas Mathieu Maxence Maxime Mickaël Nicolas Paul Pierre "
        "Quentin Raphaël Robin Romain Rémi Sébastien Thibault Thomas Théo Valentin Victor "
        "Vincent"
    ),
    ('Lyon', 1990, 'Woman'): (
        "Alexandra Alexia Alice Amandine Amélie Anaïs Audrey Aurélie Camille Caroline "
        "Charlotte Chloé Cindy Claire Clara Clémence Coralie Céline Emma Estelle Fanny Inès "
        "Jessica Julie Juliette Justine Laetitia Laura Lisa Lucie Léa Manon Margaux Marie "
        "Marine Marion Mathilde Morgane Mélanie Mélissa Océane Pauline Sarah Sophie Élodie "
        "Émilie"
    ),
    ('Lyon', 2000, 'Man'): (
        "Adam Adrien Alexandre Alexis Anthony Antoine Arthur Axel Baptiste Bastien Benjamin "
        "Clément Corentin Dylan Enzo Florian Gabriel Guillaume Hugo Jules Julien Kévin Louis "
        "Lucas Léo Mathieu Mathis Mattéo Maxence Maxime Mohamed Nathan Nicolas Paul Pierre "
        "Quentin Raphaël Rayan Romain Thomas Théo Tom Tristan Valentin Victor Yanis"
    ),
    ('Lyon', 2000, 'Woman'): (
        "Alice Amandine Ambre Anaïs Camille Carla Charlotte Chloé Clara Clémence Célia Elisa "
        "Elise Emma Eva Inès Jade Jeanne Julie Juliette Justine Laura Lina Lisa Lola Lou "
        "Louise Lucie Léa Léna Maeva Manon Margaux Marie Marine Marion Mathilde Morgane "
        "Mélissa Noémie Océane Pauline Romane Sarah Zoé Émilie"
    ),
    ('Nantes', 1960, 'Man'): (
        "Alain Bernard Bertrand Bruno Christian Christophe Claude Daniel Denis Didier "
        "Dominique Emmanuel Fabrice Franck François Frédéric Gilles Gérard Hervé Jacky "
        "Jacques Jean Joël Laurent Lionel Loïc Luc Marc Michel Nicolas Olivier Pascal Patrice "
        "Patrick Philippe Pierre Pierrick Serge Stéphane Thierry Vincent Xavier Yann Yannick "
        "Yves Éric"
    ),
    ('Nantes', 1960, 'Woman'): (
        "Agnès Anita Anne Annie Brigitte Béatrice Carole Catherine Chantal Christelle "
        "Christine Claudine Corinne Cécile Dominique Evelyne Fabienne Florence Françoise "
        "Frédérique Hélène Isabelle Jocelyne Karine Laurence Lydie Marie Martine Maryline "
        "Mireille Monique Muriel Myriam Nadine Nathalie Nelly Nicole Pascale Patricia Régine "
        "Sandrine Sophie Sylvie Valérie Véronique Élisabeth"
    ),
    ('Nantes', 1970, 'Man'): (
        "Anthony Antoine Arnaud Benoît Bertrand Bruno Christophe Cyrille Cédric Damien David "
        "Denis Dominique Emmanuel Fabien Fabrice Franck François Frédéric Gaëtan Gregory "
        "Guillaume Hervé Julien Jérôme Laurent Ludovic Michael Mickaël Nicolas Olivier Pascal "
        "Patrice Philippe Pierre Regis Samuel Stéphane Sylvain Sébastien Thierry Thomas "
        "Vincent Xavier Yann Éric"
    ),
    ('Nantes', 1970, 'Woman'): (
        "Alexandra Anne Aurélie Béatrice Carine Carole Caroline Catherine Christelle "
        "Christine Chrystelle Claire Corinne Cécile Céline Delphine Emmanuelle Estelle "
        "Fabienne Florence Gaelle Geraldine Hélène Isabelle Karine Katia Laetitia Laurence "
        "Magali Marie Myriam Nadege Nathalie Patricia Sabrina Sandra Sandrine Severine Sonia "
        "Sophie Stéphanie Sylvie Valérie Vanessa Virginie Véronique"
    ),
    ('Nantes', 1980, 'Man'): (
        "Adrien Alexandre Anthony Antoine Arnaud Aurélien Benjamin Benoît Christophe Clément "
        "Cédric Damien David Emmanuel Fabien Florent Florian François Frédéric Gaëtan Gregory "
        "Guillaume Jonathan Julien Jérémy Jérôme Kévin Laurent Ludovic Mathieu Matthieu "
        "Maxime Mickaël Nicolas Olivier Pierre Romain Samuel Simon Stéphane Sylvain Sébastien "
        "Thomas Vincent Yann Yoann"
    ),
    ('Nantes', 1980, 'Woman'): (
        "Adeline Alexandra Amandine Amélie Anaïs Angelique Anne Audrey Aurélie Camille "
        "Caroline Charlotte Cindy Claire Cécile Céline Delphine Elise Emmanuelle Fanny Hélène "
        "Jennifer Jessica Julie Laetitia Laura Lucie Marie Marine Marion Mathilde Morgane "
        "Mélanie Nathalie Pauline Sabrina Sandra Sandrine Sarah Solène Sophie Stéphanie "
        "Vanessa Virginie Élodie Émilie"
    ),
    ('Nantes', 1990, 'Man'): (
        "Adrien Alexandre Alexis Anthony Antoine Arnaud Arthur Aurélien Axel Baptiste Bastien "
        "Benjamin Clément Corentin Damien David Dylan Erwan Florian François Guillaume Hugo "
        "Jonathan Jordan Julien Jérémy Kévin Louis Lucas Mathieu Matthieu Maxime Nathan "
        "Nicolas Paul Pierre Quentin Romain Simon Steven Sébastien Thomas Théo Valentin "
        "Victor Vincent"
    ),
    ('Nantes', 1990, 'Woman'): (
        "Adeline Alice Amandine Amélie Anaïs Audrey Aurélie Camille Caroline Charlotte "
        "Charlène Chloé Cindy Claire Clara Clémence Coralie Céline Elise Emma Estelle Fanny "
        "Julie Juliette Justine Laura Louise Lucie Léa Maeva Manon Margaux Marie Marine "
        "Marion Mathilde Morgane Mélanie Mélissa Noémie Océane Ophélie Pauline Sarah Élodie "
        "Émilie"
    ),
    ('Nantes', 2000, 'Man'): (
        "Adrien Alexandre Alexis Antoine Arthur Axel Baptiste Benjamin Clément Corentin "
        "Dorian Dylan Enzo Evan Florian Hugo Jules Julien Killian Kévin Louis Lucas Léo Mael "
        "Martin Mathieu Mathis Mathéo Mattéo Maxence Maxime Nathan Nicolas Noah Paul Pierre "
        "Quentin Raphaël Romain Simon Thomas Théo Titouan Tom Valentin Victor"
    ),
    ('Nantes', 2000, 'Woman'): (
        "Agathe Alice Amandine Anaïs Camille Charlotte Chloé Clara Clémence Elisa Elise Emma "
        "Eva Inès Jade Jeanne Julie Juliette Justine Laura Lilou Lisa Lola Lou Louise Lucie "
        "Léa Léna Maelys Maeva Manon Margaux Margot Marie Marine Marion Mathilde Maëlle "
        "Morgane Noémie Océane Pauline Romane Sarah Zoé Émilie"
    ),
    ('Quebec', 1960, 'Man'): (
        "Alain André Benoît Bernard Christian Claude Daniel Denis François Gilles Guy Gérard "
        "Jacques Jean Jean-Guy Jean-Marc Jean-Paul Jean-Pierre Louis Luc Marc Marcel Mario "
        "Martin Michel Pierre René Richard Robert Réjean Serge Stéphane Sylvain Yves Yvon"
    ),
    ('Quebec', 1960, 'Woman'): (
        "Anne Brigitte Carole Caroline Chantal Chantale Christiane Céline Danielle Diane "
        "France Francine Hélène Johanne Josée Julie Linda Line Lise Louise Lucie Madeleine "
        "Manon Marie Marie-Claire Marie-Josée Martine Michèle Nathalie Nicole Sonia Suzanne "
        "Sylvaine Sylviane Sylvie Élaine"
    ),
    ('Quebec', 1970, 'Man'): (
        "Alain Alexandre Benoît Carl Christian Daniel David Dominic François Frédéric "
        "Jean-François Jean-Philippe Jean-Sébastien Jonathan Louis Luc Marc Marc-André Martin "
        "Mathieu Michel Nicolas Pascal Patrick Philippe Pierre Simon Steve Stéphane Sylvain "
        "Sébastien Vincent Yannick Éric"
    ),
    ('Quebec', 1970, 'Woman'): (
        "Anick Annie Caroline Catherine Chantal Christine Geneviève Isabelle Johanne Josiane "
        "Josée Julie Karine Lyne Marie-Claude Marie-France Marie-Josée Marie-Ève Martine "
        "Mélanie Mélissa Nadia Nancy Nathalie Pascale Sandra Sonia Sophie Stéphanie Valérie "
        "Véronique Émilie"
    ),
    ('Quebec', 1980, 'Man'): (
        "Alexandre Benoît Carl Charles Christian Christopher Daniel Danny Dany Dave David "
        "Dominic Francis François Frédéric Gabriel Guillaume Jason Jean-François "
        "Jean-Philippe Jonathan Julien Kévin Marc Marc-André Martin Mathieu Maxime Michael "
        "Michel Nicolas Olivier Pascal Patrick Philippe Pierre-Luc Samuel Simon Steve "
        "Stéphane Sylvain Sébastien Vincent Yannick Éric Étienne"
    ),
    ('Quebec', 1980, 'Woman'): (
        "Alexandra Amélie Anne-Marie Annie Audrey Caroline Catherine Christine Cindy Claudia "
        "Cynthia Gabrielle Geneviève Isabelle Jennifer Jessica Joanie Josée Julie Karine Kim "
        "Marie-Claude Marie-Hélène Marie-Josée Marie-Pier Marie-Ève Martine Maude Mylene "
        "Myriam Mélanie Mélissa Nancy Nathalie Patricia Sabrina Sandra Sarah Sonia Sophie "
        "Stéphanie Valérie Vanessa Vicky Véronique Émilie"
    ),
    ('Quebec', 1990, 'Man'): (
        "Alex Alexandre Alexis Anthony Antoine Benjamin Charles Christopher Cédric Daniel "
        "David Francis François Frédéric Félix Gabriel Guillaume Jason Jean-Philippe Jérémie "
        "Jimmy Jonathan Julien Jérémy Keven Kévin Marc-André Marc-Antoine Mathieu Maxime "
        "Michael Nicolas Olivier Patrick Philippe Raphaël Samuel Simon Steven Sébastien "
        "Thomas Tommy Vincent William Éric Étienne"
    ),
    ('Quebec', 1990, 'Woman'): (
        "Alexandra Amélie Andréanne Ariane Audrey Camille Caroline Cassandra Catherine Chloé "
        "Claudia Cynthia Elizabeth Frédérique Gabrielle Geneviève Isabelle Jade Jennifer "
        "Jessica Joanie Julie Justine Karine Kim Laurence Laurie Marianne Marie-Pier "
        "Marie-Ève Maude Myriam Mélanie Mélissa Noémie Roxanne Sabrina Samantha Sarah Sophie "
        "Stéphanie Valérie Vanessa Vicky Véronique Émilie"
    ),
    ('Quebec', 2000, 'Man'): (
        "Adam Alex Alexandre Alexis Anthony Antoine Benjamin Brandon Charles Christopher "
        "Cédric David Dylan Félix Gabriel Guillaume Jacob Jérémie Jonathan Jordan Julien "
        "Justin Jérémy Kévin Loïc Marc-Antoine Mathieu Mathis Maxime Michael Nathan Nicolas "
        "Olivier Philippe Raphaël Samuel Simon Thomas Tommy Tristan Vincent William Xavier "
        "Zachary Émile Étienne"
    ),
    ('Quebec', 2000, 'Woman'): (
        "Alexandra Alexia Alicia Amélie Annabelle Ariane Arianne Audrey Camille Catherine "
        "Charlotte Chloé Coralie Daphnée Elizabeth Emma Emy Florence Gabrielle Jade Jessica "
        "Juliette Justine Laurence Laurie Léa Marianne Mathilde Maude Maya Megan Melodie "
        "Mégane Noémie Océane Rosalie Sabrina Sandrine Sara Sarah Sophie Victoria Zoe Ève "
        "Élodie Émilie"
    ),
}

# Independent family-name pools. INSEE 1961–2000 department aggregates
# from https://www.insee.fr/fr/statistiques/3536630 (spelling normalized).
# Montréal administrative region, Institut de la statistique du Québec
# https://statistique.quebec.ca/en/fichier/noms-de-famille-au-quebec-aspects-statistiques-distribution-spatiale.pdf
REGIONAL_FAMILIES = {
    "Lyon": (
        "Martin Garcia Martinez Bernard Durand Blanc Morel Lopez Sanchez Perrin Faure "
        "Perez Robert Roux Dumas Laurent Perret Roche Michel Thomas Vincent Fernandez "
        "Giraud Brun Bonnet Richard Petit Besson Rodriguez Fournier Bertrand Girard "
        "Gauthier Poncet Delorme Guillot Meunier Gaillard Berger Jacquet Reynaud Bouvier "
        "Garnier Hernandez Navarro Gonzalez Rey Perrier Dubois Simon David Ruiz Grange "
        "Arnaud Dufour Vial Mathieu Lacroix Joly Boyer Gomez André Pereira Clément"
    ),
    "Nantes": (
        "Martin David Moreau Gautier Richard Durand Rousseau Guérin Robert Briand Mahé "
        "Bernard Chevalier Leray Robin Guillet Lucas Tessier Hamon Guilbaud Thomas "
        "Renaud Pineau Leroux Ménard Simon Viaud Garnier Marchand Moyon Charrier "
        "Blanchard Olivier Terrien Foucher Bonnet Hervé Dupont Macé Gérard Leduc Guillou "
        "Lebreton Sorin Lambert Leroy Deniaud Girard Launay Guihéneuf Michaud Guibert "
        "André Hervouet Monnier Douillard Bouyer Maillard Chauvin Lefeuvre Gauthier "
        "Allain Denis Perraud Gaudin"
    ),
    "Montréal": (
        "Tremblay Nguyen Gagnon Roy Patel Côté Gauthier Bouchard Morin Leblanc Pelletier "
        "Bélanger Ouellet Martin Lavoie Gagné Joseph Bergeron Lévesque Lefebvre Paquette "
        "Poirier Boucher Tran Girard Desjardins Fortin Hébert Beaulieu Lapointe Caron "
        "Fournier Leclerc Pierre Dubé Legault Cloutier Lalonde Jean Parent Smith Richard "
        "Simard Landry St-Pierre Grenier Martel Thibault Michaud Leduc"
    ),
}
