import json
import random
import os
from datetime import datetime

# ============================================================
#  BASE DE DATOS DE PREGUNTAS (más de 120 preguntas)
#  Distribuidas en 8 categorías de 15 preguntas cada una
# ============================================================

PREGUNTAS = [
    # ---- 1. TECNOLOGÍA E IA ----
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué tipo de IA se espera que participe activamente en la toma de decisiones en 2026?", "opciones_es": ["A) IA Generativa", "B) IA Agéntica", "C) IA Predictiva", "D) IA Reactiva"], "respuesta": "B", "pregunta_en": "What type of AI is expected to actively participate in decision-making in 2026?", "opciones_en": ["A) Generative AI", "B) Agentic AI", "C) Predictive AI", "D) Reactive AI"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Cómo se llaman los robots humanoides que trabajarán junto a humanos en empresas en 2026?", "opciones_es": ["A) Androides", "B) Cobots 2.0", "C) Autómatas", "D) Drones"], "respuesta": "B", "pregunta_en": "What are the humanoid robots that will work alongside humans in companies in 2026 called?", "opciones_en": ["A) Androids", "B) Cobots 2.0", "C) Automatons", "D) Drones"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué tecnología permitirá que los vehículos se muevan sin conductor en las ciudades en 2026?", "opciones_es": ["A) IoT", "B) Movilidad autónoma", "C) Realidad Aumentada", "D) Blockchain"], "respuesta": "B", "pregunta_en": "What technology will allow vehicles to move without a driver in cities in 2026?", "opciones_en": ["A) IoT", "B) Autonomous mobility", "C) Augmented Reality", "D) Blockchain"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué institución destacó la biotecnología y la energía como tendencias clave para 2026?", "opciones_es": ["A) NASA", "B) MIT", "C) OpenAI", "D) Google DeepMind"], "respuesta": "B", "pregunta_en": "Which institution highlighted biotechnology and energy as key trends for 2026?", "opciones_en": ["A) NASA", "B) MIT", "C) OpenAI", "D) Google DeepMind"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué concepto se refiere al uso de IA para optimizar el consumo energético?", "opciones_es": ["A) Green IA", "B) IA Sostenible", "C) Eco IA", "D) IA Renovable"], "respuesta": "A", "pregunta_en": "What concept refers to the use of AI to optimize energy consumption?", "opciones_en": ["A) Green AI", "B) Sustainable AI", "C) Eco AI", "D) Renewable AI"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué tipo de realidad combina elementos virtuales con el mundo real?", "opciones_es": ["A) Realidad Virtual", "B) Realidad Aumentada", "C) Realidad Mixta", "D) Realidad Extendida"], "respuesta": "B", "pregunta_en": "What type of reality combines virtual elements with the real world?", "opciones_en": ["A) Virtual Reality", "B) Augmented Reality", "C) Mixed Reality", "D) Extended Reality"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué empresa mencionó que la IA en 2026 no solo resumirá artículos sino que participará activamente?", "opciones_es": ["A) Google", "B) Microsoft", "C) Amazon", "D) Apple"], "respuesta": "B", "pregunta_en": "Which company mentioned that AI in 2026 will not only summarize articles but also actively participate?", "opciones_en": ["A) Google", "B) Microsoft", "C) Amazon", "D) Apple"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué avance promete transformar la logística en 2026?", "opciones_es": ["A) Drones de reparto", "B) Automatización inteligente", "C) Impresión 3D", "D) Blockchain"], "respuesta": "B", "pregunta_en": "What advancement promises to transform logistics in 2026?", "opciones_en": ["A) Delivery drones", "B) Intelligent automation", "C) 3D printing", "D) Blockchain"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué término describe la tendencia de buscar tecnología que genere 'fricción intencionada'?", "opciones_es": ["A) Disrupción digital", "B) Fricción digital", "C) Minimalismo digital", "D) Desconexión digital"], "respuesta": "B", "pregunta_en": "What term describes the trend of seeking technology that generates 'intentional friction'?", "opciones_en": ["A) Digital disruption", "B) Digital friction", "C) Digital minimalism", "D) Digital disconnection"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué país será sede del Mundial de Fútbol 2026 junto a Estados Unidos y México?", "opciones_es": ["A) Canadá", "B) Brasil", "C) Argentina", "D) Inglaterra"], "respuesta": "A", "pregunta_en": "Which country will host the 2026 Soccer World Cup along with the USA and Mexico?", "opciones_en": ["A) Canada", "B) Brazil", "C) Argentina", "D) England"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué sistema operativo es el más utilizado en servidores web?", "opciones_es": ["A) Windows", "B) Linux", "C) macOS", "D) Unix"], "respuesta": "B", "pregunta_en": "Which operating system is the most used on web servers?", "opciones_en": ["A) Windows", "B) Linux", "C) macOS", "D) Unix"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué lenguaje de programación es conocido por su uso en inteligencia artificial y ciencia de datos?", "opciones_es": ["A) Java", "B) C++", "C) Python", "D) JavaScript"], "respuesta": "C", "pregunta_en": "Which programming language is known for its use in artificial intelligence and data science?", "opciones_en": ["A) Java", "B) C++", "C) Python", "D) JavaScript"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué empresa desarrolló el asistente virtual Alexa?", "opciones_es": ["A) Google", "B) Microsoft", "C) Amazon", "D) Apple"], "respuesta": "C", "pregunta_en": "Which company developed the virtual assistant Alexa?", "opciones_en": ["A) Google", "B) Microsoft", "C) Amazon", "D) Apple"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué tecnología permite a los dispositivos conectarse a internet sin cables?", "opciones_es": ["A) Bluetooth", "B) Wi-Fi", "C) NFC", "D) RFID"], "respuesta": "B", "pregunta_en": "What technology allows devices to connect to the internet without cables?", "opciones_en": ["A) Bluetooth", "B) Wi-Fi", "C) NFC", "D) RFID"]},
    {"categoria": "Tecnología e IA", "pregunta_es": "¿Qué unidad de medida se usa para la frecuencia de los procesadores?", "opciones_es": ["A) Gigabytes", "B) Megahertz", "C) Gigahertz", "D) Terabytes"], "respuesta": "C", "pregunta_en": "Which unit of measurement is used for processor frequency?", "opciones_en": ["A) Gigabytes", "B) Megahertz", "C) Gigahertz", "D) Terabytes"]},

    # ---- 2. CIENCIA Y NATURALEZA ----
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué planeta es conocido como el 'planeta rojo'?", "opciones_es": ["A) Venus", "B) Marte", "C) Júpiter", "D) Saturno"], "respuesta": "B", "pregunta_en": "Which planet is known as the 'Red Planet'?", "opciones_en": ["A) Venus", "B) Mars", "C) Jupiter", "D) Saturn"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Cuál es el animal más grande del mundo?", "opciones_es": ["A) Elefante africano", "B) Ballena azul", "C) Tiburón ballena", "D) Calamar gigante"], "respuesta": "B", "pregunta_en": "What is the largest animal in the world?", "opciones_en": ["A) African elephant", "B) Blue whale", "C) Whale shark", "D) Giant squid"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué elemento químico es más abundante en el universo?", "opciones_es": ["A) Oxígeno", "B) Carbono", "C) Hidrógeno", "D) Helio"], "respuesta": "C", "pregunta_en": "What chemical element is most abundant in the universe?", "opciones_en": ["A) Oxygen", "B) Carbon", "C) Hydrogen", "D) Helium"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Cuál es la capa más externa de la Tierra?", "opciones_es": ["A) Manto", "B) Núcleo", "C) Corteza", "D) Atmósfera"], "respuesta": "C", "pregunta_en": "What is the outermost layer of the Earth?", "opciones_en": ["A) Mantle", "B) Core", "C) Crust", "D) Atmosphere"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué proceso utilizan las plantas para fabricar su alimento?", "opciones_es": ["A) Respiración", "B) Fotosíntesis", "C) Fermentación", "D) Digestión"], "respuesta": "B", "pregunta_en": "What process do plants use to make their food?", "opciones_en": ["A) Respiration", "B) Photosynthesis", "C) Fermentation", "D) Digestion"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Cuál es la unidad básica de la vida?", "opciones_es": ["A) Átomo", "B) Molécula", "C) Célula", "D) Tejido"], "respuesta": "C", "pregunta_en": "What is the basic unit of life?", "opciones_en": ["A) Atom", "B) Molecule", "C) Cell", "D) Tissue"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué gas es esencial para la respiración humana?", "opciones_es": ["A) Oxígeno", "B) Nitrógeno", "C) Dióxido de carbono", "D) Argón"], "respuesta": "A", "pregunta_en": "What gas is essential for human respiration?", "opciones_en": ["A) Oxygen", "B) Nitrogen", "C) Carbon dioxide", "D) Argon"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué estrella es el centro del sistema solar?", "opciones_es": ["A) Sirio", "B) Alpha Centauri", "C) El Sol", "D) Vega"], "respuesta": "C", "pregunta_en": "Which star is at the center of the solar system?", "opciones_en": ["A) Sirius", "B) Alpha Centauri", "C) The Sun", "D) Vega"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué tipo de animal es el delfín?", "opciones_es": ["A) Pez", "B) Reptil", "C) Mamífero", "D) Anfibio"], "respuesta": "C", "pregunta_en": "What type of animal is a dolphin?", "opciones_en": ["A) Fish", "B) Reptile", "C) Mammal", "D) Amphibian"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Cuál es el río más largo del mundo?", "opciones_es": ["A) Nilo", "B) Amazonas", "C) Yangtsé", "D) Misisipi"], "respuesta": "A", "pregunta_en": "What is the longest river in the world?", "opciones_en": ["A) Nile", "B) Amazon", "C) Yangtze", "D) Mississippi"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué fenómeno natural se mide con la escala de Richter?", "opciones_es": ["A) Huracanes", "B) Tsunamis", "C) Terremotos", "D) Tornados"], "respuesta": "C", "pregunta_en": "What natural phenomenon is measured with the Richter scale?", "opciones_en": ["A) Hurricanes", "B) Tsunamis", "C) Earthquakes", "D) Tornadoes"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué parte de la planta absorbe agua y nutrientes del suelo?", "opciones_es": ["A) Tallo", "B) Hojas", "C) Flores", "D) Raíces"], "respuesta": "D", "pregunta_en": "What part of the plant absorbs water and nutrients from the soil?", "opciones_en": ["A) Stem", "B) Leaves", "C) Flowers", "D) Roots"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué animal es conocido como el 'rey de la selva'?", "opciones_es": ["A) Tigre", "B) León", "C) Elefante", "D) Oso"], "respuesta": "B", "pregunta_en": "What animal is known as the 'king of the jungle'?", "opciones_en": ["A) Tiger", "B) Lion", "C) Elephant", "D) Bear"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué planeta es el más grande del sistema solar?", "opciones_es": ["A) Saturno", "B) Júpiter", "C) Neptuno", "D) Urano"], "respuesta": "B", "pregunta_en": "Which planet is the largest in the solar system?", "opciones_en": ["A) Saturn", "B) Jupiter", "C) Neptune", "D) Uranus"]},
    {"categoria": "Ciencia y Naturaleza", "pregunta_es": "¿Qué tipo de energía proviene del calor interno de la Tierra?", "opciones_es": ["A) Solar", "B) Eólica", "C) Geotérmica", "D) Hidráulica"], "respuesta": "C", "pregunta_en": "What type of energy comes from the Earth's internal heat?", "opciones_en": ["A) Solar", "B) Wind", "C) Geothermal", "D) Hydraulic"]},

    # ---- 3. HISTORIA Y GEOGRAFÍA ----
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Quién fue el primer emperador romano?", "opciones_es": ["A) Julio César", "B) Augusto", "C) Nerón", "D) Trajano"], "respuesta": "B", "pregunta_en": "Who was the first Roman emperor?", "opciones_en": ["A) Julius Caesar", "B) Augustus", "C) Nero", "D) Trajan"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿En qué año llegó Cristóbal Colón a América?", "opciones_es": ["A) 1492", "B) 1498", "C) 1500", "D) 1510"], "respuesta": "A", "pregunta_en": "In what year did Christopher Columbus arrive in America?", "opciones_en": ["A) 1492", "B) 1498", "C) 1500", "D) 1510"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Cuál es la capital de Australia?", "opciones_es": ["A) Sídney", "B) Melbourne", "C) Canberra", "D) Brisbane"], "respuesta": "C", "pregunta_en": "What is the capital of Australia?", "opciones_en": ["A) Sydney", "B) Melbourne", "C) Canberra", "D) Brisbane"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Qué país tiene la mayor población del mundo?", "opciones_es": ["A) India", "B) China", "C) Estados Unidos", "D) Indonesia"], "respuesta": "A", "pregunta_en": "Which country has the largest population in the world?", "opciones_en": ["A) India", "B) China", "C) United States", "D) Indonesia"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Qué civilización construyó Machu Picchu?", "opciones_es": ["A) Azteca", "B) Maya", "C) Inca", "D) Olmeca"], "respuesta": "C", "pregunta_en": "Which civilization built Machu Picchu?", "opciones_en": ["A) Aztec", "B) Mayan", "C) Inca", "D) Olmec"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Cuál es el océano más grande del mundo?", "opciones_es": ["A) Atlántico", "B) Índico", "C) Pacífico", "D) Glacial Ártico"], "respuesta": "C", "pregunta_en": "What is the largest ocean in the world?", "opciones_en": ["A) Atlantic", "B) Indian", "C) Pacific", "D) Arctic Ocean"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿En qué continente se encuentra el desierto del Sahara?", "opciones_es": ["A) Asia", "B) África", "C) América del Norte", "D) Australia"], "respuesta": "B", "pregunta_en": "On which continent is the Sahara Desert located?", "opciones_en": ["A) Asia", "B) Africa", "C) North America", "D) Australia"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Qué país tiene forma de bota?", "opciones_es": ["A) España", "B) Italia", "C) Grecia", "D) Portugal"], "respuesta": "B", "pregunta_en": "Which country is shaped like a boot?", "opciones_en": ["A) Spain", "B) Italy", "C) Greece", "D) Portugal"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Quién pintó la Mona Lisa?", "opciones_es": ["A) Miguel Ángel", "B) Rafael", "C) Leonardo da Vinci", "D) Caravaggio"], "respuesta": "C", "pregunta_en": "Who painted the Mona Lisa?", "opciones_en": ["A) Michelangelo", "B) Raphael", "C) Leonardo da Vinci", "D) Caravaggio"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Cuál es la ciudad más poblada del mundo en 2026?", "opciones_es": ["A) Tokio", "B) Delhi", "C) Shanghái", "D) México"], "respuesta": "B", "pregunta_en": "What is the most populous city in the world in 2026?", "opciones_en": ["A) Tokyo", "B) Delhi", "C) Shanghai", "D) Mexico City"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Qué imperio fue gobernado por Gengis Kan?", "opciones_es": ["A) Otomano", "B) Mongol", "C) Persa", "D) Romano"], "respuesta": "B", "pregunta_en": "Which empire was ruled by Genghis Khan?", "opciones_en": ["A) Ottoman", "B) Mongol", "C) Persian", "D) Roman"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Cuál es la montaña más alta del mundo?", "opciones_es": ["A) K2", "B) Everest", "C) Aconcagua", "D) Kilimanjaro"], "respuesta": "B", "pregunta_en": "What is the highest mountain in the world?", "opciones_en": ["A) K2", "B) Everest", "C) Aconcagua", "D) Kilimanjaro"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Qué país europeo tiene la mayor extensión territorial?", "opciones_es": ["A) Alemania", "B) Francia", "C) España", "D) Rusia"], "respuesta": "D", "pregunta_en": "Which European country has the largest land area?", "opciones_en": ["A) Germany", "B) France", "C) Spain", "D) Russia"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿En qué año cayó el Muro de Berlín?", "opciones_es": ["A) 1987", "B) 1989", "C) 1990", "D) 1991"], "respuesta": "B", "pregunta_en": "In what year did the Berlin Wall fall?", "opciones_en": ["A) 1987", "B) 1989", "C) 1990", "D) 1991"]},
    {"categoria": "Historia y Geografía", "pregunta_es": "¿Qué país africano es conocido como 'la perla de África'?", "opciones_es": ["A) Sudáfrica", "B) Uganda", "C) Kenia", "D) Tanzania"], "respuesta": "B", "pregunta_en": "Which African country is known as the 'Pearl of Africa'?", "opciones_en": ["A) South Africa", "B) Uganda", "C) Kenya", "D) Tanzania"]},

    # ---- 4. DEPORTES ----
    {"categoria": "Deportes", "pregunta_es": "¿Qué deporte se juega con una raqueta y una pelota amarilla?", "opciones_es": ["A) Tenis", "B) Pádel", "C) Squash", "D) Bádminton"], "respuesta": "A", "pregunta_en": "Which sport is played with a racket and a yellow ball?", "opciones_en": ["A) Tennis", "B) Padel", "C) Squash", "D) Badminton"]},
    {"categoria": "Deportes", "pregunta_es": "¿Cuántos jugadores tiene un equipo de fútbol en el campo?", "opciones_es": ["A) 9", "B) 10", "C) 11", "D) 12"], "respuesta": "C", "pregunta_en": "How many players does a soccer team have on the field?", "opciones_en": ["A) 9", "B) 10", "C) 11", "D) 12"]},
    {"categoria": "Deportes", "pregunta_es": "¿Qué país ha ganado más Copas del Mundo de fútbol?", "opciones_es": ["A) Argentina", "B) Alemania", "C) Brasil", "D) Italia"], "respuesta": "C", "pregunta_en": "Which country has won the most Soccer World Cups?", "opciones_en": ["A) Argentina", "B) Germany", "C) Brazil", "D) Italy"]},
    {"categoria": "Deportes", "pregunta_es": "¿Quién es conocido como 'La Pulga' en el fútbol?", "opciones_es": ["A) Cristiano Ronaldo", "B) Lionel Messi", "C) Neymar", "D) Mbappé"], "respuesta": "B", "pregunta_en": "Who is known as 'The Flea' in soccer?", "opciones_en": ["A) Cristiano Ronaldo", "B) Lionel Messi", "C) Neymar", "D) Mbappé"]},
    {"categoria": "Deportes", "pregunta_es": "¿Qué deporte se practica en la Fórmula 1?", "opciones_es": ["A) Motociclismo", "B) Automovilismo", "C) Ciclismo", "D) Náutica"], "respuesta": "B", "pregunta_en": "What sport is practiced in Formula 1?", "opciones_en": ["A) Motorcycling", "B) Motorsport", "C) Cycling", "D) Sailing"]},
    {"categoria": "Deportes", "pregunta_es": "¿Cuál es el deporte nacional de Japón?", "opciones_es": ["A) Béisbol", "B) Sumo", "C) Judo", "D) Kárate"], "respuesta": "B", "pregunta_en": "What is the national sport of Japan?", "opciones_en": ["A) Baseball", "B) Sumo", "C) Judo", "D) Karate"]},
    {"categoria": "Deportes", "pregunta_es": "¿Qué nadador posee el récord de más medallas olímpicas?", "opciones_es": ["A) Michael Phelps", "B) Mark Spitz", "C) Ian Thorpe", "D) Ryan Lochte"], "respuesta": "A", "pregunta_en": "Which swimmer holds the record for the most Olympic medals?", "opciones_en": ["A) Michael Phelps", "B) Mark Spitz", "C) Ian Thorpe", "D) Ryan Lochte"]},
    {"categoria": "Deportes", "pregunta_es": "¿Qué equipo de baloncesto tiene más campeonatos de la NBA?", "opciones_es": ["A) Los Angeles Lakers", "B) Boston Celtics", "C) Chicago Bulls", "D) Golden State Warriors"], "respuesta": "B", "pregunta_en": "Which basketball team has the most NBA championships?", "opciones_en": ["A) Los Angeles Lakers", "B) Boston Celtics", "C) Chicago Bulls", "D) Golden State Warriors"]},
    {"categoria": "Deportes", "pregunta_es": "¿Qué torneo de tenis se juega sobre hierba?", "opciones_es": ["A) Roland Garros", "B) Wimbledon", "C) Abierto de Australia", "D) US Open"], "respuesta": "B", "pregunta_en": "Which tennis tournament is played on grass?", "opciones_en": ["A) Roland Garros", "B) Wimbledon", "C) Australian Open", "D) US Open"]},
    {"categoria": "Deportes", "pregunta_es": "¿Qué país es famoso por el rugby?", "opciones_es": ["A) Nueva Zelanda", "B) Sudáfrica", "C) Inglaterra", "D) Todas las anteriores"], "respuesta": "D", "pregunta_en": "Which country is famous for rugby?", "opciones_en": ["A) New Zealand", "B) South Africa", "C) England", "D) All of the above"]},
    {"categoria": "Deportes", "pregunta_es": "¿Qué deporte incluye modalidades como 'sparring' y 'formas'?", "opciones_es": ["A) Taekwondo", "B) Esgrima", "C) Boxeo", "D) Lucha libre"], "respuesta": "A", "pregunta_en": "What sport includes modalities like 'sparring' and 'forms'?", "opciones_en": ["A) Taekwondo", "B) Fencing", "C) Boxing", "D) Wrestling"]},
    {"categoria": "Deportes", "pregunta_es": "¿Cuánto dura un partido de fútbol reglamentario (sin tiempo extra)?", "opciones_es": ["A) 80 minutos", "B) 90 minutos", "C) 100 minutos", "D) 120 minutos"], "respuesta": "B", "pregunta_en": "How long does a regular soccer match last (without extra time)?", "opciones_en": ["A) 80 minutes", "B) 90 minutes", "C) 100 minutes", "D) 120 minutes"]},
    {"categoria": "Deportes", "pregunta_es": "¿Qué deporte se juega con un disco de caucho?", "opciones_es": ["A) Hockey sobre hielo", "B) Hockey sobre césped", "C) Polo", "D) Lacrosse"], "respuesta": "A", "pregunta_en": "What sport is played with a rubber disk?", "opciones_en": ["A) Ice hockey", "B) Field hockey", "C) Polo", "D) Lacrosse"]},
    {"categoria": "Deportes", "pregunta_es": "¿Quién es el máximo goleador histórico de la selección argentina?", "opciones_es": ["A) Diego Maradona", "B) Gabriel Batistuta", "C) Lionel Messi", "D) Sergio Agüero"], "respuesta": "C", "pregunta_en": "Who is the all-time top scorer for the Argentine national team?", "opciones_en": ["A) Diego Maradona", "B) Gabriel Batistuta", "C) Lionel Messi", "D) Sergio Agüero"]},
    {"categoria": "Deportes", "pregunta_es": "¿Qué evento deportivo se celebra cada cuatro años y reúne a atletas de todo el mundo?", "opciones_es": ["A) Copa Mundial", "B) Juegos Olímpicos", "C) Campeonato Mundial", "D) Tour de Francia"], "respuesta": "B", "pregunta_en": "What sporting event is held every four years and brings together athletes from around the world?", "opciones_en": ["A) World Cup", "B) Olympic Games", "C) World Championship", "D) Tour de France"]},

    # ---- 5. ENTRETENIMIENTO ----
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué película de 2026 fue la más taquillera?", "opciones_es": ["A) Avatar 3", "B) Fast & Furious 11", "C) Avengers: Secret Wars", "D) Star Wars: New Order"], "respuesta": "C", "pregunta_en": "What 2026 movie was the highest-grossing?", "opciones_en": ["A) Avatar 3", "B) Fast & Furious 11", "C) Avengers: Secret Wars", "D) Star Wars: New Order"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué cantante es conocido como el 'Rey del Pop'?", "opciones_es": ["A) Elvis Presley", "B) Michael Jackson", "C) Prince", "D) Freddie Mercury"], "respuesta": "B", "pregunta_en": "Which singer is known as the 'King of Pop'?", "opciones_en": ["A) Elvis Presley", "B) Michael Jackson", "C) Prince", "D) Freddie Mercury"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué serie de televisión de 2026 fue la más vista en streaming?", "opciones_es": ["A) Stranger Things (temporada 5)", "B) The Crown (temporada 7)", "C) The Witcher (temporada 4)", "D) One Piece (live action)"], "respuesta": "A", "pregunta_en": "What 2026 TV series was the most watched on streaming?", "opciones_en": ["A) Stranger Things (season 5)", "B) The Crown (season 7)", "C) The Witcher (season 4)", "D) One Piece (live action)"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué banda de rock británica es conocida por el álbum 'The Dark Side of the Moon'?", "opciones_es": ["A) The Beatles", "B) Pink Floyd", "C) Led Zeppelin", "D) The Rolling Stones"], "respuesta": "B", "pregunta_en": "Which British rock band is known for the album 'The Dark Side of the Moon'?", "opciones_en": ["A) The Beatles", "B) Pink Floyd", "C) Led Zeppelin", "D) The Rolling Stones"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué actor interpreta a Iron Man en el Universo Cinematográfico de Marvel?", "opciones_es": ["A) Chris Evans", "B) Robert Downey Jr.", "C) Chris Hemsworth", "D) Scarlett Johansson"], "respuesta": "B", "pregunta_en": "Which actor plays Iron Man in the Marvel Cinematic Universe?", "opciones_en": ["A) Chris Evans", "B) Robert Downey Jr.", "C) Chris Hemsworth", "D) Scarlett Johansson"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué plataforma de streaming lanzó la serie 'The Last of Us'?", "opciones_es": ["A) Netflix", "B) Disney+", "C) HBO Max", "D) Amazon Prime"], "respuesta": "C", "pregunta_en": "Which streaming platform released the series 'The Last of Us'?", "opciones_en": ["A) Netflix", "B) Disney+", "C) HBO Max", "D) Amazon Prime"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué videojuego es conocido por su modo 'Battle Royale'?", "opciones_es": ["A) Minecraft", "B) Fortnite", "C) Among Us", "D) Roblox"], "respuesta": "B", "pregunta_en": "Which video game is known for its 'Battle Royale' mode?", "opciones_en": ["A) Minecraft", "B) Fortnite", "C) Among Us", "D) Roblox"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué cantante argentina ganó el Grammy Latino a Mejor Álbum Pop en 2026?", "opciones_es": ["A) Lali", "B) Tini", "C) María Becerra", "D) Nicki Nicole"], "respuesta": "C", "pregunta_en": "Which Argentine singer won the Latin Grammy for Best Pop Album in 2026?", "opciones_en": ["A) Lali", "B) Tini", "C) María Becerra", "D) Nicki Nicole"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué película de Disney se estrenó en 2026 como nueva versión de un clásico animado?", "opciones_es": ["A) El Rey León 2", "B) La Sirenita 2", "C) Blanca Nieves (live action)", "D) Hércules (live action)"], "respuesta": "C", "pregunta_en": "What Disney movie was released in 2026 as a new version of a classic animated film?", "opciones_en": ["A) The Lion King 2", "B) The Little Mermaid 2", "C) Snow White (live action)", "D) Hercules (live action)"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué youtuber mexicano es conocido por sus videos de terror y misterio?", "opciones_es": ["A) Luisito Comunica", "B) DrossRotzank", "C) Werevertumorro", "D) Ricardo Pérez"], "respuesta": "B", "pregunta_en": "Which Mexican YouTuber is known for his horror and mystery videos?", "opciones_en": ["A) Luisito Comunica", "B) DrossRotzank", "C) Werevertumorro", "D) Ricardo Pérez"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué grupo de K-pop es el más famoso en 2026?", "opciones_es": ["A) BTS", "B) BLACKPINK", "C) EXO", "D) TWICE"], "respuesta": "A", "pregunta_en": "Which K-pop group is the most famous in 2026?", "opciones_en": ["A) BTS", "B) BLACKPINK", "C) EXO", "D) TWICE"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué juego de mesa es conocido como 'el juego de la vida'?", "opciones_es": ["A) Monopoly", "B) Juego de la Vida", "C) Risk", "D) Scrabble"], "respuesta": "B", "pregunta_en": "What board game is known as 'the game of life'?", "opciones_en": ["A) Monopoly", "B) Game of Life", "C) Risk", "D) Scrabble"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué libro de la saga de Harry Potter es el primero?", "opciones_es": ["A) La cámara secreta", "B) La piedra filosofal", "C) El prisionero de Azkaban", "D) El cáliz de fuego"], "respuesta": "B", "pregunta_en": "What book in the Harry Potter saga is the first?", "opciones_en": ["A) The Chamber of Secrets", "B) The Philosopher's Stone", "C) The Prisoner of Azkaban", "D) The Goblet of Fire"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué artista plástico pintó 'La noche estrellada'?", "opciones_es": ["A) Pablo Picasso", "B) Vincent van Gogh", "C) Claude Monet", "D) Salvador Dalí"], "respuesta": "B", "pregunta_en": "Which artist painted 'The Starry Night'?", "opciones_en": ["A) Pablo Picasso", "B) Vincent van Gogh", "C) Claude Monet", "D) Salvador Dalí"]},
    {"categoria": "Entretenimiento", "pregunta_es": "¿Qué festival de música se celebra en la playa de Benicàssim, España?", "opciones_es": ["A) Coachella", "B) Glastonbury", "C) FIB (Festival Internacional de Benicàssim)", "D) Tomorrowland"], "respuesta": "C", "pregunta_en": "What music festival is held on the beach of Benicàssim, Spain?", "opciones_en": ["A) Coachella", "B) Glastonbury", "C) FIB (Benicàssim International Festival)", "D) Tomorrowland"]},

    # ---- 6. ACTUALIDAD Y TENDENCIAS 2026 ----
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué tendencia busca menos ruido y más significado en 2026?", "opciones_es": ["A) Conexión emocional", "B) Minimalismo digital", "C) Desconexión total", "D) Consumo responsable"], "respuesta": "A", "pregunta_en": "What trend seeks less noise and more meaning in 2026?", "opciones_en": ["A) Emotional connection", "B) Digital minimalism", "C) Total disconnection", "D) Responsible consumption"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué país celebra su 250 aniversario en 2026?", "opciones_es": ["A) México", "B) Estados Unidos", "C) Francia", "D) Reino Unido"], "respuesta": "B", "pregunta_en": "Which country celebrates its 250th anniversary in 2026?", "opciones_en": ["A) Mexico", "B) United States", "C) France", "D) United Kingdom"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué tipo de IA se espera que sea más autónoma en 2026?", "opciones_es": ["A) IA Generativa", "B) IA Agéntica", "C) IA Predictiva", "D) IA Explicable"], "respuesta": "B", "pregunta_en": "What type of AI is expected to be more autonomous in 2026?", "opciones_en": ["A) Generative AI", "B) Agentic AI", "C) Predictive AI", "D) Explainable AI"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué empresa destacó que la IA participará activamente en la toma de decisiones?", "opciones_es": ["A) Google", "B) Microsoft", "C) Apple", "D) Amazon"], "respuesta": "B", "pregunta_en": "Which company highlighted that AI will actively participate in decision-making?", "opciones_en": ["A) Google", "B) Microsoft", "C) Apple", "D) Amazon"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué concepto describe el uso de IA para reducir el impacto ambiental?", "opciones_es": ["A) IA Sostenible", "B) Green IA", "C) Eco IA", "D) IA Verde"], "respuesta": "B", "pregunta_en": "What concept describes the use of AI to reduce environmental impact?", "opciones_en": ["A) Sustainable AI", "B) Green AI", "C) Eco AI", "D) Green AI"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué tendencia de moda se caracteriza por prendas sin cálculo?", "opciones_es": ["A) Estilo calculado", "B) Estilo relajado", "C) Estilo minimalista", "D) Estilo maximalista"], "respuesta": "B", "pregunta_en": "What fashion trend is characterized by clothes that look effortless?", "opciones_en": ["A) Calculated style", "B) Laid-back style", "C) Minimalist style", "D) Maximalist style"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué término describe a los adultos que disfrutan de actividades infantiles?", "opciones_es": ["A) Kidults", "B) Adultescentes", "C) Peter Pan", "D) Boomerang"], "respuesta": "A", "pregunta_en": "What term describes adults who enjoy children's activities?", "opciones_en": ["A) Kidults", "B) Adultescents", "C) Peter Pan", "D) Boomerang"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué evento deportivo reúne a 48 selecciones en 2026?", "opciones_es": ["A) Copa del Mundo", "B) Copa América", "C) Eurocopa", "D) Juegos Olímpicos"], "respuesta": "A", "pregunta_en": "What sporting event brings together 48 teams in 2026?", "opciones_en": ["A) World Cup", "B) Copa América", "C) Eurocup", "D) Olympic Games"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué tipo de experiencias busca la gente en 2026 según las tendencias?", "opciones_es": ["A) Experiencias virtuales", "B) Experiencias que profundicen la conciencia", "C) Experiencias de lujo", "D) Experiencias extremas"], "respuesta": "B", "pregunta_en": "What kind of experiences are people looking for in 2026 according to trends?", "opciones_en": ["A) Virtual experiences", "B) Experiences that deepen awareness", "C) Luxury experiences", "D) Extreme experiences"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué país sudamericano sufrió terremotos en junio de 2026?", "opciones_es": ["A) Chile", "B) Perú", "C) Argentina", "D) Colombia"], "respuesta": "A", "pregunta_en": "Which South American country suffered earthquakes in June 2026?", "opciones_en": ["A) Chile", "B) Peru", "C) Argentina", "D) Colombia"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué industria está siendo revolucionada por la impresión 3D en 2026?", "opciones_es": ["A) Automotriz", "B) Médica", "C) Alimentaria", "D) Todas las anteriores"], "respuesta": "D", "pregunta_en": "Which industry is being revolutionized by 3D printing in 2026?", "opciones_en": ["A) Automotive", "B) Medical", "C) Food", "D) All of the above"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué nueva red social se popularizó en 2026 entre los jóvenes?", "opciones_es": ["A) Clips", "B) Vibe", "C) Threads 2.0", "D) TikTok sigue siendo la más usada"], "respuesta": "D", "pregunta_en": "Which new social network became popular among young people in 2026?", "opciones_en": ["A) Clips", "B) Vibe", "C) Threads 2.0", "D) TikTok is still the most used"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué problema ambiental es uno de los más urgentes en 2026?", "opciones_es": ["A) Deforestación", "B) Contaminación plástica", "C) Cambio climático", "D) Todos los anteriores"], "respuesta": "D", "pregunta_en": "Which environmental problem is one of the most urgent in 2026?", "opciones_en": ["A) Deforestation", "B) Plastic pollution", "C) Climate change", "D) All of the above"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué país es el mayor productor de energía solar en 2026?", "opciones_es": ["A) China", "B) Estados Unidos", "C) Alemania", "D) India"], "respuesta": "A", "pregunta_en": "Which country is the largest producer of solar energy in 2026?", "opciones_en": ["A) China", "B) United States", "C) Germany", "D) India"]},
    {"categoria": "Actualidad 2026", "pregunta_es": "¿Qué avance médico se logró en 2026 para tratar el cáncer?", "opciones_es": ["A) Vacuna universal", "B) Terapia genética personalizada", "C) Nanobots en sangre", "D) Todas las anteriores"], "respuesta": "D", "pregunta_en": "What medical advancement was achieved in 2026 to treat cancer?", "opciones_en": ["A) Universal vaccine", "B) Personalized gene therapy", "C) Nanobots in blood", "D) All of the above"]},

    # ---- 7. CULTURA GENERAL ----
    {"categoria": "Cultura General", "pregunta_es": "¿Qué instrumento tiene 88 teclas?", "opciones_es": ["A) Violín", "B) Piano", "C) Guitarra", "D) Arpa"], "respuesta": "B", "pregunta_en": "What instrument has 88 keys?", "opciones_en": ["A) Violin", "B) Piano", "C) Guitar", "D) Harp"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Cuál es el libro más vendido de la historia (después de la Biblia)?", "opciones_es": ["A) El Quijote", "B) Harry Potter", "C) El Principito", "D) Cien años de soledad"], "respuesta": "C", "pregunta_en": "What is the best-selling book in history (after the Bible)?", "opciones_en": ["A) Don Quixote", "B) Harry Potter", "C) The Little Prince", "D) One Hundred Years of Solitude"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué idioma tiene más hablantes nativos en el mundo?", "opciones_es": ["A) Inglés", "B) Chino mandarín", "C) Hindi", "D) Español"], "respuesta": "B", "pregunta_en": "Which language has the most native speakers in the world?", "opciones_en": ["A) English", "B) Mandarin Chinese", "C) Hindi", "D) Spanish"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué símbolo químico corresponde al oro?", "opciones_es": ["A) Au", "B) Ag", "C) Fe", "D) Cu"], "respuesta": "A", "pregunta_en": "What chemical symbol corresponds to gold?", "opciones_en": ["A) Au", "B) Ag", "C) Fe", "D) Cu"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Cuántos huesos tiene el cuerpo humano adulto?", "opciones_es": ["A) 206", "B) 208", "C) 210", "D) 212"], "respuesta": "A", "pregunta_en": "How many bones does the adult human body have?", "opciones_en": ["A) 206", "B) 208", "C) 210", "D) 212"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué ciudad es la capital de Argentina?", "opciones_es": ["A) Buenos Aires", "B) Córdoba", "C) Rosario", "D) Mendoza"], "respuesta": "A", "pregunta_en": "What city is the capital of Argentina?", "opciones_en": ["A) Buenos Aires", "B) Córdoba", "C) Rosario", "D) Mendoza"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué planeta del sistema solar tiene el día más corto?", "opciones_es": ["A) Mercurio", "B) Venus", "C) Júpiter", "D) Marte"], "respuesta": "C", "pregunta_en": "Which planet in the solar system has the shortest day?", "opciones_en": ["A) Mercury", "B) Venus", "C) Jupiter", "D) Mars"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué famoso científico desarrolló la teoría de la relatividad?", "opciones_es": ["A) Isaac Newton", "B) Albert Einstein", "C) Stephen Hawking", "D) Niels Bohr"], "respuesta": "B", "pregunta_en": "What famous scientist developed the theory of relativity?", "opciones_en": ["A) Isaac Newton", "B) Albert Einstein", "C) Stephen Hawking", "D) Niels Bohr"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué océano es el más pequeño del mundo?", "opciones_es": ["A) Índico", "B) Atlántico", "C) Glacial Ártico", "D) Pacífico"], "respuesta": "C", "pregunta_en": "What is the smallest ocean in the world?", "opciones_en": ["A) Indian", "B) Atlantic", "C) Arctic Ocean", "D) Pacific"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué bebida se obtiene de la fermentación de la uva?", "opciones_es": ["A) Cerveza", "B) Vino", "C) Sidra", "D) Mezcal"], "respuesta": "B", "pregunta_en": "What drink is obtained from the fermentation of grapes?", "opciones_en": ["A) Beer", "B) Wine", "C) Cider", "D) Mezcal"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué país tiene la bandera con una hoja de arce?", "opciones_es": ["A) Estados Unidos", "B) Canadá", "C) Australia", "D) Nueva Zelanda"], "respuesta": "B", "pregunta_en": "Which country has a flag with a maple leaf?", "opciones_en": ["A) United States", "B) Canada", "C) Australia", "D) New Zealand"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué color se obtiene al mezclar rojo y azul?", "opciones_es": ["A) Verde", "B) Naranja", "C) Morado", "D) Amarillo"], "respuesta": "C", "pregunta_en": "What color is obtained by mixing red and blue?", "opciones_en": ["A) Green", "B) Orange", "C) Purple", "D) Yellow"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué animal es símbolo de la sabiduría en muchas culturas?", "opciones_es": ["A) Lechuza", "B) Águila", "C) Cuervo", "D) Lobo"], "respuesta": "A", "pregunta_en": "What animal is a symbol of wisdom in many cultures?", "opciones_en": ["A) Owl", "B) Eagle", "C) Crow", "D) Wolf"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Cuál es el metal más ligero?", "opciones_es": ["A) Aluminio", "B) Litio", "C) Titanio", "D) Magnesio"], "respuesta": "B", "pregunta_en": "Which is the lightest metal?", "opciones_en": ["A) Aluminum", "B) Lithium", "C) Titanium", "D) Magnesium"]},
    {"categoria": "Cultura General", "pregunta_es": "¿Qué invento es atribuido a Alexander Graham Bell?", "opciones_es": ["A) Lámpara incandescente", "B) Teléfono", "C) Fonógrafo", "D) Motor eléctrico"], "respuesta": "B", "pregunta_en": "What invention is attributed to Alexander Graham Bell?", "opciones_en": ["A) Incandescent lamp", "B) Telephone", "C) Phonograph", "D) Electric motor"]},

    # ---- 8. MEDIO AMBIENTE Y SOSTENIBILIDAD ----
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué gas de efecto invernadero es el más abundante en la atmósfera?", "opciones_es": ["A) Dióxido de carbono (CO2)", "B) Metano (CH4)", "C) Óxido nitroso (N2O)", "D) Vapor de agua"], "respuesta": "D", "pregunta_en": "Which greenhouse gas is the most abundant in the atmosphere?", "opciones_en": ["A) Carbon dioxide (CO2)", "B) Methane (CH4)", "C) Nitrous oxide (N2O)", "D) Water vapor"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué porcentaje aproximado del agua del planeta es dulce?", "opciones_es": ["A) 3%", "B) 10%", "C) 25%", "D) 50%"], "respuesta": "A", "pregunta_en": "What approximate percentage of the planet's water is fresh?", "opciones_en": ["A) 3%", "B) 10%", "C) 25%", "D) 50%"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué práctica ayuda a reducir la contaminación por plásticos?", "opciones_es": ["A) Reciclaje", "B) Reutilización", "C) Reducción de consumo", "D) Todas las anteriores"], "respuesta": "D", "pregunta_en": "What practice helps reduce plastic pollution?", "opciones_en": ["A) Recycling", "B) Reusing", "C) Reducing consumption", "D) All of the above"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué energía renovable utiliza el calor del interior de la Tierra?", "opciones_es": ["A) Solar", "B) Eólica", "C) Geotérmica", "D) Mareomotriz"], "respuesta": "C", "pregunta_en": "Which renewable energy uses the heat from the Earth's interior?", "opciones_en": ["A) Solar", "B) Wind", "C) Geothermal", "D) Tidal"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué animal es un indicador de la salud de los océanos?", "opciones_es": ["A) Ballena", "B) Coral", "C) Tiburón", "D) Pez payaso"], "respuesta": "B", "pregunta_en": "What animal is an indicator of ocean health?", "opciones_en": ["A) Whale", "B) Coral", "C) Shark", "D) Clownfish"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué tipo de contaminación produce el smog en las ciudades?", "opciones_es": ["A) Contaminación acústica", "B) Contaminación lumínica", "C) Contaminación atmosférica", "D) Contaminación del suelo"], "respuesta": "C", "pregunta_en": "What type of pollution produces smog in cities?", "opciones_en": ["A) Noise pollution", "B) Light pollution", "C) Air pollution", "D) Soil pollution"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué país lidera la producción de energía eólica en 2026?", "opciones_es": ["A) China", "B) Estados Unidos", "C) Alemania", "D) Dinamarca"], "respuesta": "A", "pregunta_en": "Which country leads in wind energy production in 2026?", "opciones_en": ["A) China", "B) United States", "C) Germany", "D) Denmark"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué fecha se celebra el Día de la Tierra?", "opciones_es": ["A) 22 de abril", "B) 5 de junio", "C) 21 de marzo", "D) 7 de octubre"], "respuesta": "A", "pregunta_en": "What date is Earth Day celebrated?", "opciones_en": ["A) April 22", "B) June 5", "C) March 21", "D) October 7"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué es la huella de carbono?", "opciones_es": ["A) La cantidad de CO2 que emitimos", "B) La cantidad de árboles que talamos", "C) El consumo de agua", "D) La contaminación acústica"], "respuesta": "A", "pregunta_en": "What is the carbon footprint?", "opciones_en": ["A) The amount of CO2 we emit", "B) The number of trees we cut down", "C) Water consumption", "D) Noise pollution"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué ecosistema es conocido como 'los pulmones del planeta'?", "opciones_es": ["A) La Amazonía", "B) Los océanos", "C) Los bosques boreales", "D) Los manglares"], "respuesta": "A", "pregunta_en": "Which ecosystem is known as 'the lungs of the planet'?", "opciones_en": ["A) The Amazon", "B) The oceans", "C) Boreal forests", "D) Mangroves"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué problema causa la acidificación de los océanos?", "opciones_es": ["A) Calentamiento global", "B) Aumento del CO2", "C) Contaminación por petróleo", "D) Sobrepesca"], "respuesta": "B", "pregunta_en": "What problem causes ocean acidification?", "opciones_en": ["A) Global warming", "B) Increase in CO2", "C) Oil pollution", "D) Overfishing"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué acción cotidiana ayuda a ahorrar agua?", "opciones_es": ["A) Cerrar el grifo al enjabonarse", "B) Regar las plantas al mediodía", "C) Lavar el coche con manguera", "D) Duchas largas"], "respuesta": "A", "pregunta_en": "What daily action helps save water?", "opciones_en": ["A) Turn off the tap while soaping", "B) Water plants at noon", "C) Wash the car with a hose", "D) Long showers"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué tipo de energía es más limpia?", "opciones_es": ["A) Carbón", "B) Petróleo", "C) Solar", "D) Gas natural"], "respuesta": "C", "pregunta_en": "What type of energy is the cleanest?", "opciones_en": ["A) Coal", "B) Oil", "C) Solar", "D) Natural gas"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué animal marino está en peligro de extinción por el calentamiento global?", "opciones_es": ["A) Tortuga marina", "B) Delfín", "C) Ballena jorobada", "D) Todas las anteriores"], "respuesta": "D", "pregunta_en": "Which marine animal is in danger of extinction due to global warming?", "opciones_en": ["A) Sea turtle", "B) Dolphin", "C) Humpback whale", "D) All of the above"]},
    {"categoria": "Medio Ambiente", "pregunta_es": "¿Qué se puede hacer para reducir el uso de plásticos de un solo uso?", "opciones_es": ["A) Usar botellas reutilizables", "B) Usar bolsas de tela", "C) Evitar cubiertos de plástico", "D) Todas las anteriores"], "respuesta": "D", "pregunta_en": "What can be done to reduce the use of single-use plastics?", "opciones_en": ["A) Use reusable bottles", "B) Use cloth bags", "C) Avoid plastic utensils", "D) All of the above"]},
]

# ============================================================
#  FUNCIONES PARA GUARDAR Y CARGAR PUNTUACIONES
# ============================================================

ARCHIVO_PUNTUACIONES = "puntuaciones.json"

def cargar_puntuaciones():
    """Carga el historial de puntuaciones desde un archivo JSON."""
    if os.path.exists(ARCHIVO_PUNTUACIONES):
        with open(ARCHIVO_PUNTUACIONES, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except:
                return {}
    return {}

def guardar_puntuacion(nombre, puntuacion, total, categoria, idioma):
    """Guarda una nueva puntuación en el archivo JSON."""
    datos = cargar_puntuaciones()
    if nombre not in datos:
        datos[nombre] = []
    datos[nombre].append({
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "puntuacion": puntuacion,
        "total": total,
        "categoria": categoria,
        "idioma": idioma
    })
    with open(ARCHIVO_PUNTUACIONES, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

def mostrar_puntuaciones(nombre=None):
    """Muestra el ranking de puntuaciones (top 10) y el historial de un usuario."""
    datos = cargar_puntuaciones()
    if not datos:
        print("\n📭 No hay puntuaciones guardadas aún.")
        return

    # Mostrar ranking general (mejores puntuaciones)
    print("\n🏆 RANKING GENERAL (Top 10 mejores puntuaciones)")
    print("-" * 50)
    ranking = []
    for usuario, partidas in datos.items():
        for p in partidas:
            ranking.append((usuario, p["puntuacion"], p["total"], p["categoria"], p["idioma"]))
    # Ordenar por puntuación descendente
    ranking.sort(key=lambda x: x[1], reverse=True)
    top10 = ranking[:10]
    for i, (usuario, puntos, total, cat, idioma) in enumerate(top10, 1):
        print(f"{i}. {usuario}: {puntos}/{total}  ({cat})  [{idioma}]")
    print("-" * 50)

    # Si se especifica un usuario, mostrar su historial
    if nombre and nombre in datos:
        print(f"\n📊 Historial de {nombre}:")
        for p in datos[nombre]:
            print(f"  - {p['fecha']}: {p['puntuacion']}/{p['total']} ({p['categoria']}) [{p['idioma']}]")
    elif nombre:
        print(f"\n⚠️ No se encontraron partidas de '{nombre}'.")

# ============================================================
#  LÓGICA PRINCIPAL DEL QUIZ
# ============================================================

def obtener_preguntas_segun_categoria(categoria, idioma):
    """Filtra las preguntas por categoría y devuelve una lista con el formato adecuado."""
    if categoria == "Todas":
        seleccionadas = PREGUNTAS.copy()
    else:
        seleccionadas = [p for p in PREGUNTAS if p["categoria"] == categoria]
    # Mezclar y tomar 15 (o menos si no hay suficientes)
    random.shuffle(seleccionadas)
    return seleccionadas[:15]

def ejecutar_quiz(nombre_usuario, categoria, idioma="es"):
    """Ejecuta una partida con las opciones dadas."""
    preguntas = obtener_preguntas_segun_categoria(categoria, idioma)
    if not preguntas:
        print("❌ No hay preguntas para esta categoría.")
        return

    print(f"\n🎯 Comenzando quiz: {categoria} (Idioma: {'Español' if idioma == 'es' else 'Inglés'})")
    print(f"👤 Jugador: {nombre_usuario}")
    print("-" * 50)

    puntuacion = 0
    total = len(preguntas)

    for i, p in enumerate(preguntas, 1):
        # Seleccionar texto según idioma
        if idioma == "en":
            pregunta = p["pregunta_en"]
            opciones = p["opciones_en"]
        else:  # español por defecto
            pregunta = p["pregunta_es"]
            opciones = p["opciones_es"]

        print(f"\n📌 Pregunta {i}/{total} [{p['categoria']}]")
        print(pregunta)
        for opcion in opciones:
            print(f"   {opcion}")

        respuesta = input("\n👉 Tu respuesta (A, B, C o D): ").strip().upper()
        while respuesta not in ["A", "B", "C", "D"]:
            respuesta = input("❌ Opción inválida. Elige A, B, C o D: ").strip().upper()

        if respuesta == p["respuesta"]:
            print("✅ ¡Correcto!")
            puntuacion += 1
        else:
            print(f"❌ Incorrecto. La respuesta correcta era: {p['respuesta']}")

    # Guardar puntuación
    guardar_puntuacion(nombre_usuario, puntuacion, total, categoria, idioma)

    # Mostrar resultado
    print("\n" + "="*50)
    print("   🏁 RESULTADO FINAL")
    print("="*50)
    print(f"   Puntuación: {puntuacion}/{total}")
    porcentaje = (puntuacion/total)*100
    print(f"   Porcentaje: {porcentaje:.1f}%")
    if porcentaje >= 90:
        print("   🏆 ¡Excelente! Eres un genio.")
    elif porcentaje >= 70:
        print("   🌟 ¡Muy bien!")
    elif porcentaje >= 50:
        print("   📚 No está mal, sigue practicando.")
    else:
        print("   📖 ¡Ánimo! Vuelve a intentarlo.")
    print("="*50)

# ============================================================
#  MENÚ PRINCIPAL
# ============================================================

def menu_principal():
    """Menú interactivo del quiz."""
    idioma = "es"  # español por defecto
    nombre_usuario = None

    while True:
        print("\n" + "="*60)
        print("   🧠 QUIZ DE CULTURA GENERAL 2026")
        print("="*60)
        print("1. Jugar")
        print("2. Ver ranking y puntuaciones")
        print("3. Cambiar idioma (actual: {})".format("Español" if idioma == "es" else "English"))
        print("4. Salir")
        print("="*60)

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            # Pedir nombre si no está definido
            if not nombre_usuario:
                nombre_usuario = input("👤 Ingresa tu nombre de usuario: ").strip()
                if not nombre_usuario:
                    nombre_usuario = "Anónimo"
            # Elegir categoría
            print("\n📂 Categorías disponibles:")
            categorias = sorted(set(p["categoria"] for p in PREGUNTAS))
            for i, cat in enumerate(categorias, 1):
                print(f"   {i}. {cat}")
            print(f"   {len(categorias)+1}. Todas (mezcladas)")
            try:
                opc_cat = int(input("Elige el número de categoría: "))
                if 1 <= opc_cat <= len(categorias):
                    categoria = categorias[opc_cat-1]
                elif opc_cat == len(categorias)+1:
                    categoria = "Todas"
                else:
                    print("❌ Opción inválida. Se usará 'Todas'.")
                    categoria = "Todas"
            except:
                print("❌ Entrada inválida. Se usará 'Todas'.")
                categoria = "Todas"

            # Ejecutar quiz
            ejecutar_quiz(nombre_usuario, categoria, idioma)

        elif opcion == "2":
            mostrar_puntuaciones(nombre_usuario)

        elif opcion == "3":
            if idioma == "es":
                idioma = "en"
                print("🌐 Idioma cambiado a Inglés.")
            else:
                idioma = "es"
                print("🌐 Idioma cambiado a Español.")

        elif opcion == "4":
            print("👋 ¡Hasta luego! Gracias por jugar.")
            break

        else:
            print("❌ Opción inválida. Intenta de nuevo.")

# ============================================================
#  EJECUCIÓN PRINCIPAL
# ============================================================

if __name__ == "__main__":
    menu_principal()