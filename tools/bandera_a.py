# Libro de la bandera · capítulos 1 a 4
# José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · CC BY-NC-SA 4.0
from base import T, caja, p, ul, ol, linea, tabla, cita, tres, cifras, Q
import bandera_svg as B


def fig_portada():
    return B.svg_fig(760, 420, B.bandera(0, 10, 760),
                     T("The flag of the United States: 50 white stars on a blue union and 13 red and white stripes.",
                       "La bandera de los Estados Unidos: 50 estrellas blancas sobre una unión azul y 13 franjas rojas y blancas."),
                     T("The 50-star flag, in use since July 4, 1960, drawn with its official proportions.",
                       "La bandera de 50 estrellas, en uso desde el 4 de julio de 1960, dibujada con sus proporciones oficiales."), " portada-bandera")


# ---------------------------------------------------------------- Capítulo 1
def cap1():
    return dict(
        n=1,
        titulo=T("A flag for a new country", "Una bandera para un país nuevo"),
        desc=T("From the flags of the colonies to the Flag Resolution of June 14, 1777, the mystery of who designed it, and the meaning of its colors.",
               "De las banderas de las colonias a la Resolución de la Bandera del 14 de junio de 1777, el misterio de quién la diseñó y el sentido de sus colores."),
        secciones=[
            ("antes", T("Before the Stars and Stripes", "Antes de las barras y estrellas"),
             p(T("Until 1776, the thirteen colonies were part of the British Empire and flew British flags. When the war for independence began in 1775, the colonists needed a flag of their own, but there was no single design. Each regiment and each colony used its own: a pine tree, a rattlesnake with the words “Don’t Tread on Me,” a crescent moon.",
                   "Hasta 1776, las trece colonias formaban parte del Imperio británico y usaban banderas británicas. Cuando empezó la guerra de independencia en 1775, los colonos necesitaban una bandera propia, pero no había un diseño único. Cada regimiento y cada colonia usaba la suya: un pino, una serpiente de cascabel con las palabras «Don’t Tread on Me» («No me pises»), una luna creciente."),
               T("On January 1, 1776, according to tradition, George Washington’s army raised the <strong>Grand Union Flag</strong> (also called the Continental Colors) on Prospect Hill, near Boston. It already had <strong>13 red and white stripes</strong>, one for each colony, but in the corner it still carried the British flag. The colonists were fighting for their rights, but they had not yet declared independence.",
                 "El 1 de enero de 1776, según la tradición, el ejército de George Washington izó la <strong>bandera de la Gran Unión</strong> (también llamada Colores Continentales) en Prospect Hill, cerca de Boston. Ya tenía <strong>13 franjas rojas y blancas</strong>, una por cada colonia, pero en la esquina todavía llevaba la bandera británica. Los colonos luchaban por sus derechos, pero aún no habían declarado la independencia.")) +
             B.foto("escena-prospect-hill.webp",
                    T("Soldiers of the Continental Army in winter coats raise a flag with 13 red and white stripes and the British flag in the corner, on a snowy hill.",
                      "Soldados del Ejército Continental con abrigos de invierno izan una bandera de 13 franjas rojas y blancas con la bandera británica en la esquina, en una colina nevada."),
                    T("The Grand Union Flag on Prospect Hill, January 1776 (illustration).", "La bandera de la Gran Unión en Prospect Hill, enero de 1776 (ilustración).")) +
             caja("dato", T("Why did it still carry the British flag?", "¿Por qué llevaba todavía la bandera británica?"),
                  p(T("In January 1776, many colonists still hoped to reach an agreement with the king. The Declaration of Independence came six months later, on July 4, 1776. After that, the British flag in the corner no longer made sense.",
                      "En enero de 1776, muchos colonos todavía esperaban llegar a un acuerdo con el rey. La Declaración de Independencia llegó seis meses después, el 4 de julio de 1776. A partir de entonces, la bandera británica de la esquina ya no tenía sentido.")))),
            ("resolucion", T("The Flag Resolution of 1777", "La Resolución de la Bandera de 1777"),
             p(T("On <strong>June 14, 1777</strong>, the Second Continental Congress approved a resolution of only one sentence. It was the birth certificate of the flag:",
                 "El <strong>14 de junio de 1777</strong>, el Segundo Congreso Continental aprobó una resolución de una sola oración. Fue el acta de nacimiento de la bandera:")) +
             cita("“Resolved, That the flag of the thirteen United States be thirteen stripes, alternate red and white; that the union be thirteen stars, white in a blue field, representing a new constellation.”",
                  "«Se resuelve que la bandera de los trece Estados Unidos sea de trece franjas, alternadas rojas y blancas; que la unión sea de trece estrellas, blancas en un campo azul, que representen una nueva constelación».",
                  T("Flag Resolution, Continental Congress, June 14, 1777", "Resolución de la Bandera, Congreso Continental, 14 de junio de 1777")) +
             p(T("The resolution called the new country “a new constellation”: thirteen stars that shine together. But it did not say how to arrange the stars, how big the flag should be, or which shade of red or blue to use. For many years, each flag maker did it in their own way. Some placed the stars in a circle, others in rows.",
                 "La resolución llamó al nuevo país «una nueva constelación»: trece estrellas que brillan juntas. Pero no decía cómo colocar las estrellas, de qué tamaño debía ser la bandera ni qué tono de rojo o de azul usar. Durante muchos años, cada fabricante la hizo a su manera. Unos ponían las estrellas en círculo y otros en filas."))),
            ("quien", T("Who designed it?", "¿Quién la diseñó?"),
             p(T("Many people learned in school that a seamstress from Philadelphia, <strong>Betsy Ross</strong>, sewed the first flag at the request of George Washington. Betsy Ross was real and she did make flags, but there is no document from the time that proves this story. It was first told in public in 1870, almost a hundred years later, by her grandson, William Canby, based on what the family remembered.",
                   "Muchas personas aprendieron en la escuela que una costurera de Filadelfia, <strong>Betsy Ross</strong>, cosió la primera bandera a pedido de George Washington. Betsy Ross existió y sí hacía banderas, pero no hay ningún documento de la época que pruebe esa historia. Se contó en público por primera vez en 1870, casi cien años después, por su nieto, William Canby, a partir de lo que recordaba la familia."),
               T("There is, on the other hand, a document about <strong>Francis Hopkinson</strong>, a delegate from New Jersey who signed the Declaration of Independence. In 1780 he asked Congress to pay him for several designs, including “the flag of the United States.” As payment he asked for a quarter cask of the public wine. Congress did not pay him: it said that other people had also taken part in the designs.",
                 "Sí hay, en cambio, un documento sobre <strong>Francis Hopkinson</strong>, delegado de Nueva Jersey que firmó la Declaración de Independencia. En 1780 le pidió al Congreso que le pagara varios diseños, entre ellos «la bandera de los Estados Unidos». Como pago, pidió un cuarto de barril del vino público. El Congreso no le pagó: dijo que en los diseños también habían participado otras personas.")) +
             B.foto("escena-taller-1777.webp",
                    T("A flag maker’s workshop in Philadelphia in the 1770s: a woman sews white stars on a blue cloth next to a window, surrounded by rolls of red and white fabric.",
                      "Un taller de banderas en Filadelfia en la década de 1770: una mujer cose estrellas blancas sobre una tela azul junto a una ventana, rodeada de rollos de tela roja y blanca."),
                    T("A flag maker’s workshop in Philadelphia, around 1777 (illustration).", "Un taller de banderas en Filadelfia, hacia 1777 (ilustración).")) +
             caja("dato", T("Legend or history?", "¿Leyenda o historia?"),
                  p(T("Historians separate what is <strong>documented</strong> (there are papers from the time that prove it) from what is <strong>tradition</strong> (it was passed down orally). Hopkinson’s request is documented. The story of Betsy Ross is a tradition. It is a good habit for the GED® test as well: ask yourself what evidence supports each claim.",
                      "Los historiadores separan lo que está <strong>documentado</strong> (hay papeles de la época que lo prueban) de lo que es <strong>tradición</strong> (se transmitió de palabra). La solicitud de Hopkinson está documentada. La historia de Betsy Ross es una tradición. Es un buen hábito también para el examen GED®: pregúntese qué pruebas apoyan cada afirmación.")))),
            ("colores", T("What do the colors mean?", "¿Qué significan los colores?"),
             p(T("Neither the resolution of 1777 nor any later law says what the colors of the flag mean. The explanation that is usually given comes from another symbol: the <strong>Great Seal of the United States</strong>. In 1782, Charles Thomson, the secretary of Congress, explained the colors of the seal like this:",
                   "Ni la resolución de 1777 ni ninguna ley posterior dicen qué significan los colores de la bandera. La explicación que se suele dar viene de otro símbolo: el <strong>Gran Sello de los Estados Unidos</strong>. En 1782, Charles Thomson, secretario del Congreso, explicó así los colores del sello:")) +
             tres((T("White", "Blanco"), T("Purity and innocence.", "Pureza e inocencia.")),
                  (T("Red", "Rojo"), T("Hardiness and valor.", "Fortaleza y valor.")),
                  (T("Blue", "Azul"), T("Vigilance, perseverance, and justice.", "Vigilancia, perseverancia y justicia."))) +
             p(T("What is clear is the meaning of the shapes: <strong>the stripes</strong> stand for the 13 original colonies, and <strong>the stars</strong> for the states. That is why the stars have changed over time and the stripes have stayed the same.",
                 "Lo que sí está claro es el sentido de las formas: <strong>las franjas</strong> representan las 13 colonias originales y <strong>las estrellas</strong>, los estados. Por eso las estrellas han cambiado con el tiempo y las franjas siguen siendo las mismas."))),
            ("dia", T("Flag Day: June 14", "El Día de la Bandera: 14 de junio"),
             p(T("To remember the resolution of 1777, June 14 is <strong>Flag Day</strong>. President Woodrow Wilson proclaimed it in 1916, and in 1949 Congress made it a national observance. It is not a federal holiday: offices and schools stay open, but many people fly the flag at home.",
                   "Para recordar la resolución de 1777, el 14 de junio es el <strong>Día de la Bandera</strong>. El presidente Woodrow Wilson lo proclamó en 1916, y en 1949 el Congreso lo convirtió en una conmemoración nacional. No es un día feriado federal: las oficinas y las escuelas abren, pero muchas personas ponen la bandera en su casa.")) +
             linea([("1775", T("The war for independence begins. Each regiment uses its own flag.", "Empieza la guerra de independencia. Cada regimiento usa su propia bandera.")),
                    ("1776", T("January 1: the Grand Union Flag. July 4: the Declaration of Independence.", "1 de enero: la bandera de la Gran Unión. 4 de julio: la Declaración de Independencia.")),
                    ("1777", T("June 14: the Flag Resolution. 13 stripes and 13 stars.", "14 de junio: la Resolución de la Bandera. 13 franjas y 13 estrellas.")),
                    ("1780", T("Francis Hopkinson asks Congress to pay him for the design.", "Francis Hopkinson le pide al Congreso que le pague el diseño.")),
                    ("1916", T("Woodrow Wilson proclaims Flag Day.", "Woodrow Wilson proclama el Día de la Bandera.")),
                    ("1949", T("Congress makes June 14 National Flag Day.", "El Congreso declara el 14 de junio Día Nacional de la Bandera."))])),
        ],
        recuerda=[T("The flag was born with the Flag Resolution of June 14, 1777: 13 stripes and 13 stars, “a new constellation.”", "La bandera nació con la Resolución de la Bandera del 14 de junio de 1777: 13 franjas y 13 estrellas, «una nueva constelación»."),
                  T("The stripes stand for the 13 original colonies; the stars, for the states.", "Las franjas representan las 13 colonias originales; las estrellas, los estados."),
                  T("The story of Betsy Ross is a family tradition; Francis Hopkinson’s claim is documented.", "La historia de Betsy Ross es una tradición familiar; la solicitud de Francis Hopkinson está documentada."),
                  T("June 14 is Flag Day. It is a national observance, not a federal holiday.", "El 14 de junio es el Día de la Bandera. Es una conmemoración nacional, no un feriado federal.")],
        preguntas=[
            Q(T("On what date did Congress approve the Flag Resolution?", "¿En qué fecha aprobó el Congreso la Resolución de la Bandera?"),
              [T("July 4, 1776", "4 de julio de 1776"), T("June 14, 1777", "14 de junio de 1777"), T("January 1, 1776", "1 de enero de 1776"), T("September 17, 1787", "17 de septiembre de 1787")], 1,
              T("It is the same day we celebrate Flag Day.", "Es el mismo día en que se celebra el Día de la Bandera."),
              T("The Flag Resolution was approved on June 14, 1777. That is why June 14 is Flag Day.", "La Resolución de la Bandera se aprobó el 14 de junio de 1777. Por eso el 14 de junio es el Día de la Bandera.")),
            Q(T("What do the 13 stripes of the flag stand for?", "¿Qué representan las 13 franjas de la bandera?"),
              [T("The 13 original colonies", "Las 13 colonias originales"), T("The 13 signers of the Constitution", "Los 13 firmantes de la Constitución"), T("The 13 battles of the war", "Las 13 batallas de la guerra"), T("The 13 articles of the Constitution", "Los 13 artículos de la Constitución")], 0,
              T("They have not changed since 1818.", "No han cambiado desde 1818."),
              T("The stripes stand for the 13 original colonies, which became the first 13 states.", "Las franjas representan las 13 colonias originales, que se convirtieron en los primeros 13 estados.")),
            Q(T("What did the Grand Union Flag of 1776 still have in its corner?", "¿Qué tenía todavía en la esquina la bandera de la Gran Unión de 1776?"),
              [T("A rattlesnake", "Una serpiente de cascabel"), T("Thirteen stars in a circle", "Trece estrellas en círculo"), T("The British flag", "La bandera británica"), T("A pine tree", "Un pino")], 2,
              T("Independence had not yet been declared.", "Todavía no se había declarado la independencia."),
              T("The Grand Union Flag had 13 stripes, but it kept the British flag in the corner because the colonies had not yet declared independence.", "La bandera de la Gran Unión tenía 13 franjas, pero conservaba la bandera británica en la esquina porque las colonias aún no habían declarado la independencia.")),
            Q(T("Why do historians doubt that Betsy Ross designed the first flag?", "¿Por qué los historiadores dudan de que Betsy Ross diseñara la primera bandera?"),
              [T("Because Betsy Ross never existed", "Porque Betsy Ross nunca existió"), T("Because she lived in England in 1777", "Porque vivía en Inglaterra en 1777"), T("Because Congress said so in 1780", "Porque el Congreso lo dijo en 1780"), T("Because no document of the time proves it", "Porque ningún documento de la época lo prueba")], 3,
              T("Think about the difference between tradition and document.", "Piense en la diferencia entre tradición y documento."),
              T("Betsy Ross was real and made flags, but her story was told in 1870 by her grandson and there are no papers from 1777 that prove it.", "Betsy Ross existió y hacía banderas, pero su historia la contó su nieto en 1870 y no hay papeles de 1777 que la prueben.")),
            Q(T("What did the Flag Resolution NOT say?", "¿Qué NO decía la Resolución de la Bandera?"),
              [T("That the stripes be red and white", "Que las franjas fueran rojas y blancas"), T("How to arrange the stars", "Cómo colocar las estrellas"), T("That the stars be white", "Que las estrellas fueran blancas"), T("That the field of the stars be blue", "Que el campo de las estrellas fuera azul")], 1,
              T("Some flags had the stars in a circle, others in rows.", "Algunas banderas tenían las estrellas en círculo y otras en filas."),
              T("The resolution did not say how to arrange the stars, so each flag maker placed them in their own way.", "La resolución no decía cómo colocar las estrellas, y cada fabricante las colocaba a su manera.")),
            Q(T("Where does the usual explanation of the colors (white, red, and blue) come from?", "¿De dónde viene la explicación habitual de los colores (blanco, rojo y azul)?"),
              [T("From the Flag Resolution of 1777", "De la Resolución de la Bandera de 1777"), T("From a law of 1949", "De una ley de 1949"), T("From Charles Thomson’s explanation of the Great Seal", "De la explicación de Charles Thomson sobre el Gran Sello"), T("From a letter by Betsy Ross", "De una carta de Betsy Ross")], 2,
              T("It comes from another national symbol.", "Viene de otro símbolo nacional."),
              T("In 1782 Charles Thomson explained the colors of the Great Seal: white, purity; red, valor; blue, justice. No law gives a meaning to the colors of the flag.", "En 1782, Charles Thomson explicó los colores del Gran Sello: blanco, pureza; rojo, valor; azul, justicia. Ninguna ley da un significado a los colores de la bandera.")),
        ])


# ---------------------------------------------------------------- Capítulo 2
def cap2():
    return dict(
        n=2,
        titulo=T("Stars that grow", "Estrellas que crecen"),
        desc=T("From 13 to 50 stars: the flag of Fort McHenry and the national anthem, the rule of 1818, “Old Glory,” and the high school student who designed today’s flag.",
               "De 13 a 50 estrellas: la bandera del fuerte McHenry y el himno nacional, la regla de 1818, «Old Glory» y el estudiante que diseñó la bandera de hoy."),
        secciones=[
            ("partes", T("The parts of the flag", "Las partes de la bandera"),
             p(T("Before following its history, it helps to know the names of its parts. The blue rectangle with the stars is called the <strong>union</strong> or <strong>canton</strong>. It always goes in the upper corner next to the staff. Today’s flag is 1.9 times longer than it is wide; these proportions were set by an executive order in 1959.",
                   "Antes de seguir su historia, conviene saber los nombres de sus partes. El rectángulo azul con las estrellas se llama <strong>unión</strong> o <strong>cantón</strong>. Siempre va en la esquina de arriba junto al asta. La bandera de hoy es 1.9 veces más larga que ancha; estas proporciones las fijó una orden ejecutiva en 1959.")) +
             B.partes()),
            ("quince", T("Fifteen stars and fifteen stripes", "Quince estrellas y quince franjas"),
             p(T("In 1791 Vermont joined the Union, and in 1792 Kentucky did. Congress decided to add a star <em>and</em> a stripe for each one. Starting in 1795, the flag had <strong>15 stars and 15 stripes</strong>. It is the only official flag that has had more than 13 stripes.",
                   "En 1791 entró en la Unión Vermont, y en 1792, Kentucky. El Congreso decidió añadir una estrella <em>y</em> una franja por cada uno. A partir de 1795, la bandera tuvo <strong>15 estrellas y 15 franjas</strong>. Es la única bandera oficial que ha tenido más de 13 franjas.")) +
             B.evolucion()),
            ("himno", T("Fort McHenry and the national anthem", "El fuerte McHenry y el himno nacional"),
             p(T("During the War of 1812 against Great Britain, British ships attacked <strong>Fort McHenry</strong>, which protected the port of Baltimore. The bombardment lasted about 25 hours, on September 13 and 14, 1814. A young lawyer, <strong>Francis Scott Key</strong>, watched it from a ship. At dawn he saw that the great flag of the fort was still flying: the fort had not surrendered.",
                   "Durante la guerra de 1812 contra Gran Bretaña, los barcos británicos atacaron el <strong>fuerte McHenry</strong>, que protegía el puerto de Baltimore. El bombardeo duró unas 25 horas, el 13 y el 14 de septiembre de 1814. Un joven abogado, <strong>Francis Scott Key</strong>, lo vio desde un barco. Al amanecer vio que la gran bandera del fuerte seguía ondeando: el fuerte no se había rendido."),
               T("That flag, with 15 stars and 15 stripes, measured 30 by 42 feet (about 9 by 13 meters). It had been sewn by Mary Pickersgill and her workshop in Baltimore. Today it is kept at the National Museum of American History in Washington, D.C. Key wrote a poem about that morning. With music, it became the song <em>The Star-Spangled Banner</em> (“the star-spangled flag”).",
                 "Aquella bandera, de 15 estrellas y 15 franjas, medía 30 por 42 pies (unos 9 por 13 metros). La había cosido Mary Pickersgill con su taller en Baltimore. Hoy se conserva en el Museo Nacional de Historia Estadounidense, en Washington, D. C. Key escribió un poema sobre aquella mañana. Con música, se convirtió en la canción <em>The Star-Spangled Banner</em> («La bandera tachonada de estrellas»).")) +
             B.foto("escena-fort-mchenry.webp",
                    T("Dawn over a star-shaped brick fort by the water. A huge flag with 15 stars and 15 stripes flies over the fort while smoke from the night’s bombardment clears.",
                      "Amanecer sobre un fuerte de ladrillo con forma de estrella junto al agua. Una bandera enorme de 15 estrellas y 15 franjas ondea sobre el fuerte mientras se despeja el humo del bombardeo de la noche."),
                    T("Fort McHenry at dawn, September 14, 1814 (illustration).", "El fuerte McHenry al amanecer, 14 de septiembre de 1814 (ilustración).")) +
             cita("O say can you see, by the dawn’s early light,<br>What so proudly we hailed at the twilight’s last gleaming…<br>…O say does that star-spangled banner yet wave<br>O’er the land of the free and the home of the brave?",
                  "Oh, di, ¿puedes ver, a la primera luz del alba,<br>lo que tan orgullosos saludamos en el último brillo del crepúsculo?…<br>…Oh, di, ¿ondea todavía esa bandera tachonada de estrellas<br>sobre la tierra de los libres y el hogar de los valientes?",
                  T("Francis Scott Key, 1814 (first and last lines of the first stanza)", "Francis Scott Key, 1814 (primeras y últimas líneas de la primera estrofa)")) +
             p(T("The song was popular for more than a century, but it only became the official <strong>national anthem</strong> on March 3, 1931, by a law signed by President Herbert Hoover.",
                 "La canción fue popular durante más de un siglo, pero solo se convirtió en el <strong>himno nacional</strong> oficial el 3 de marzo de 1931, por una ley que firmó el presidente Herbert Hoover."))),
            ("regla", T("The rule of 1818: the stripes stay, the stars grow", "La regla de 1818: las franjas se quedan, las estrellas crecen"),
             p(T("By 1818 there were already 20 states. If a stripe had been added for each one, the stripes would have become too thin. The <strong>Flag Act of 1818</strong> solved the problem with a rule that is still in force:",
                   "En 1818 ya había 20 estados. Si se hubiera añadido una franja por cada uno, las franjas habrían quedado demasiado finas. La <strong>Ley de la Bandera de 1818</strong> resolvió el problema con una regla que sigue vigente:")) +
             ul([T("The flag goes back to <strong>13 stripes</strong>, for the 13 original colonies.", "La bandera vuelve a tener <strong>13 franjas</strong>, por las 13 colonias originales."),
                 T("There will be <strong>one star for each state</strong>.", "Habrá <strong>una estrella por cada estado</strong>."),
                 T("When a new state joins, its star is added on the <strong>next July 4</strong>.", "Cuando entra un estado nuevo, su estrella se añade el <strong>4 de julio siguiente</strong>.")]) +
             caja("dato", T("“Old Glory”", "«Old Glory»"),
                  p(T("The flag has several nicknames: “the Stars and Stripes,” “the Star-Spangled Banner,” and “Old Glory.” The last one comes from William Driver, a sea captain from Salem, Massachusetts, who in 1831 received a flag as a gift and named it that way. Driver later moved to Nashville, Tennessee, and kept his flag through the Civil War.",
                      "La bandera tiene varios apodos: «las barras y estrellas», «la bandera tachonada de estrellas» y «Old Glory» («la Vieja Gloria»). El último viene de William Driver, un capitán de barco de Salem, Massachusetts, que en 1831 recibió una bandera de regalo y la llamó así. Driver se mudó después a Nashville, Tennessee, y conservó su bandera durante la guerra civil.")))),
            ("cincuenta", T("From 48 to 50 stars: a B-minus project", "De 48 a 50 estrellas: un proyecto con B menos"),
             p(T("In 1912, with the admission of New Mexico and Arizona, the flag reached <strong>48 stars</strong>, in six rows of eight. It was the first time an order of the President set exactly how to arrange them. That flag lasted 47 years.",
                   "En 1912, con la entrada de Nuevo México y Arizona, la bandera llegó a <strong>48 estrellas</strong>, en seis filas de ocho. Fue la primera vez que una orden del presidente fijó exactamente cómo colocarlas. Esa bandera duró 47 años."),
               T("In 1958, when there was talk that Alaska and Hawaii would become states, <strong>Robert G. Heft</strong>, a 17-year-old student from Lancaster, Ohio, cut up a 48-star flag his parents had received as a wedding present and sewed a design with <strong>50 stars</strong> for a history project. His teacher gave him a <strong>B-minus</strong> and told him that if Washington accepted it, he would change the grade.",
                 "En 1958, cuando se hablaba de que Alaska y Hawái serían estados, <strong>Robert G. Heft</strong>, un estudiante de 17 años de Lancaster, Ohio, recortó una bandera de 48 estrellas que sus padres habían recibido como regalo de boda y cosió un diseño con <strong>50 estrellas</strong> para un proyecto de historia. Su maestro le puso una <strong>B menos</strong> y le dijo que, si Washington lo aceptaba, le cambiaría la nota."),
               T("Heft sent his flag to his congressman, Walter Moeller. Among more than a thousand proposals, President Dwight D. Eisenhower chose a design like his. Alaska joined in January 1959 and the 49-star flag was used for one year. Hawaii joined in August 1959, and on <strong>July 4, 1960</strong>, the 50-star flag was raised for the first time. The teacher changed the grade to an A.",
                 "Heft envió su bandera a su congresista, Walter Moeller. Entre más de mil propuestas, el presidente Dwight D. Eisenhower eligió un diseño como el suyo. Alaska entró en enero de 1959 y la bandera de 49 estrellas se usó un año. Hawái entró en agosto de 1959, y el <strong>4 de julio de 1960</strong> se izó por primera vez la bandera de 50 estrellas. El maestro le cambió la nota a una A.")) +
             B.foto("escena-heft-1958.webp",
                    T("A teenager in 1950s clothes sews white stars onto the blue corner of a flag at a kitchen table, with scissors, thread, and a school notebook beside him.",
                      "Un adolescente con ropa de los años cincuenta cose estrellas blancas en la esquina azul de una bandera sobre la mesa de la cocina, con tijeras, hilo y un cuaderno escolar al lado."),
                    T("A school project that became the national flag, 1958 (illustration).", "Un proyecto escolar que se convirtió en la bandera nacional, 1958 (ilustración).")) +
             cifras([("27", T("official versions of the flag", "versiones oficiales de la bandera")),
                     ("1960", T("year of the 50-star flag", "año de la bandera de 50 estrellas")),
                     ("2007", T("year it became the longest-used flag", "año en que se convirtió en la bandera más duradera"))]) +
             caja("dato", T("How are the 50 stars arranged?", "¿Cómo se colocan las 50 estrellas?"),
                  p(T("In nine rows that alternate: rows of six stars and rows of five (6, 5, 6, 5, 6, 5, 6, 5, 6). Check it: 5 rows × 6 + 4 rows × 5 = 30 + 20 = 50.",
                      "En nueve filas que se alternan: filas de seis estrellas y filas de cinco (6, 5, 6, 5, 6, 5, 6, 5, 6). Compruébelo: 5 filas × 6 + 4 filas × 5 = 30 + 20 = 50.")))),
        ],
        recuerda=[T("In 1795 the flag had 15 stars and 15 stripes. It flew over Fort McHenry in 1814.", "En 1795 la bandera tenía 15 estrellas y 15 franjas. Ondeó sobre el fuerte McHenry en 1814."),
                  T("Francis Scott Key wrote <em>The Star-Spangled Banner</em> in 1814; it became the national anthem in 1931.", "Francis Scott Key escribió <em>The Star-Spangled Banner</em> en 1814; se convirtió en himno nacional en 1931."),
                  T("Since 1818: 13 stripes and one star per state, added on the July 4 after a state joins.", "Desde 1818: 13 franjas y una estrella por estado, que se añade el 4 de julio siguiente a su entrada."),
                  T("The 50-star flag, designed as a school project by Robert G. Heft, has been in use since July 4, 1960.", "La bandera de 50 estrellas, que Robert G. Heft diseñó para un proyecto escolar, se usa desde el 4 de julio de 1960.")],
        preguntas=[
            Q(T("How many stars and stripes did the flag of Fort McHenry have?", "¿Cuántas estrellas y franjas tenía la bandera del fuerte McHenry?"),
              [T("13 stars and 13 stripes", "13 estrellas y 13 franjas"), T("20 stars and 13 stripes", "20 estrellas y 13 franjas"), T("15 stars and 15 stripes", "15 estrellas y 15 franjas"), T("48 stars and 13 stripes", "48 estrellas y 13 franjas")], 2,
              T("Vermont and Kentucky had been added.", "Se habían añadido Vermont y Kentucky."),
              T("From 1795 to 1818 the flag had 15 stars and 15 stripes, the flag that Francis Scott Key saw in 1814.", "De 1795 a 1818 la bandera tuvo 15 estrellas y 15 franjas: la que vio Francis Scott Key en 1814.")),
            Q(T("Who wrote the words of the national anthem?", "¿Quién escribió la letra del himno nacional?"),
              [T("Francis Scott Key", "Francis Scott Key"), T("Francis Hopkinson", "Francis Hopkinson"), T("Francis Bellamy", "Francis Bellamy"), T("George Washington", "George Washington")], 0,
              T("He watched the bombardment of Fort McHenry.", "Vio el bombardeo del fuerte McHenry."),
              T("Francis Scott Key wrote the poem in 1814. Hopkinson is linked to the design of the flag, and Bellamy to the Pledge.", "Francis Scott Key escribió el poema en 1814. Hopkinson está ligado al diseño de la bandera, y Bellamy, al Juramento.")),
            Q(T("In what year did <em>The Star-Spangled Banner</em> officially become the national anthem?", "¿En qué año se convirtió oficialmente <em>The Star-Spangled Banner</em> en el himno nacional?"),
              [T("1814", "1814"), T("1818", "1818"), T("1916", "1916"), T("1931", "1931")], 3,
              T("It took more than a century.", "Pasó más de un siglo."),
              T("The poem is from 1814, but Congress made it the national anthem by a law signed on March 3, 1931.", "El poema es de 1814, pero el Congreso lo hizo himno nacional por una ley firmada el 3 de marzo de 1931.")),
            Q(T("What did the Flag Act of 1818 establish?", "¿Qué estableció la Ley de la Bandera de 1818?"),
              [T("One stripe and one star for each new state", "Una franja y una estrella por cada estado nuevo"), T("13 stripes and one star for each state", "13 franjas y una estrella por cada estado"), T("A fixed number of 50 stars", "Un número fijo de 50 estrellas"), T("That the stars go in a circle", "Que las estrellas vayan en círculo")], 1,
              T("The stripes went back to the original number.", "Las franjas volvieron al número original."),
              T("Since 1818 the flag has 13 stripes for the original colonies and one star for each state, added on the next July 4.", "Desde 1818 la bandera tiene 13 franjas por las colonias originales y una estrella por cada estado, que se añade el 4 de julio siguiente.")),
            Q(T("Hawaii became a state in August 1959. When was its star added to the flag?", "Hawái se convirtió en estado en agosto de 1959. ¿Cuándo se añadió su estrella a la bandera?"),
              [T("The same day, in August 1959", "El mismo día, en agosto de 1959"), T("On January 1, 1960", "El 1 de enero de 1960"), T("On July 4, 1960", "El 4 de julio de 1960"), T("On June 14, 1960", "El 14 de junio de 1960")], 2,
              T("Remember the rule of 1818.", "Recuerde la regla de 1818."),
              T("By the rule of 1818, the new star is added on the July 4 after the state joins: July 4, 1960.", "Por la regla de 1818, la estrella nueva se añade el 4 de julio siguiente a la entrada del estado: el 4 de julio de 1960.")),
            Q(T("How are the 50 stars of the current flag arranged?", "¿Cómo están colocadas las 50 estrellas de la bandera actual?"),
              [T("In a large circle", "En un gran círculo"), T("In five rows of ten", "En cinco filas de diez"), T("In six rows of eight and two extra", "En seis filas de ocho y dos sueltas"), T("In nine rows of six and five, alternating", "En nueve filas alternas de seis y de cinco")], 3,
              T("5 × 6 + 4 × 5 = 50.", "5 × 6 + 4 × 5 = 50."),
              T("The stars go in nine rows that alternate six and five stars: 5 rows of 6 and 4 rows of 5.", "Las estrellas van en nueve filas que alternan seis y cinco estrellas: 5 filas de 6 y 4 filas de 5.")),
        ])


# ---------------------------------------------------------------- Capítulo 3
def cap3():
    return dict(
        n=3,
        titulo=T("The Pledge of Allegiance", "El Juramento de Lealtad"),
        desc=T("Who wrote it, how its words and its salute changed, and why the Supreme Court decided in 1943 that no one can be forced to say it.",
               "Quién lo escribió, cómo cambiaron sus palabras y su saludo, y por qué el Tribunal Supremo decidió en 1943 que nadie puede ser obligado a recitarlo."),
        secciones=[
            ("texto", T("The words of the Pledge", "Las palabras del Juramento"),
             p(T("The <strong>Pledge of Allegiance</strong> is a promise of loyalty to the flag and to the country it represents. It is said standing, facing the flag. This is its official text (4 U.S.C. § 4):",
                   "El <strong>Juramento de Lealtad</strong> (<em>Pledge of Allegiance</em>) es una promesa de lealtad a la bandera y al país que representa. Se dice de pie, mirando a la bandera. Este es su texto oficial (4 U.S.C. § 4):")) +
             cita("“I pledge allegiance to the Flag of the United States of America, and to the Republic for which it stands, one Nation under God, indivisible, with liberty and justice for all.”",
                  "«Juro lealtad a la bandera de los Estados Unidos de América y a la república que representa: una nación bajo Dios, indivisible, con libertad y justicia para todos».",
                  T("Pledge of Allegiance, current text", "Juramento de Lealtad, texto actual")) +
             tres((T("“Allegiance”", "«Allegiance»"), T("Loyalty, faithfulness to a country.", "Lealtad, fidelidad a un país.")),
                  (T("“Republic”", "«Republic»"), T("A government in which the people elect their representatives.", "Gobierno en el que el pueblo elige a sus representantes.")),
                  (T("“Indivisible”", "«Indivisible»"), T("That cannot be divided. Written after the Civil War.", "Que no se puede dividir. Se escribió después de la guerra civil.")))),
            ("bellamy", T("Who wrote it and how it changed", "Quién lo escribió y cómo cambió"),
             p(T("It was written in 1892 by <strong>Francis Bellamy</strong>, a Baptist minister who worked for a children’s magazine, <em>The Youth’s Companion</em>. It was for the celebrations of the 400th anniversary of Columbus’s arrival in the Americas, and millions of schoolchildren recited it. Since then, the text has changed four times:",
                   "Lo escribió en 1892 <strong>Francis Bellamy</strong>, un pastor bautista que trabajaba para una revista juvenil, <em>The Youth’s Companion</em>. Era para las celebraciones de los 400 años de la llegada de Colón a América, y lo recitaron millones de escolares. Desde entonces, el texto ha cambiado cuatro veces:")) +
             linea([("1892", T("“I pledge allegiance to my Flag and the Republic for which it stands, one nation, indivisible, with liberty and justice for all.”", "«I pledge allegiance to my Flag and the Republic for which it stands, one nation, indivisible, with liberty and justice for all»: la versión original.")),
                    ("1923", T("“my Flag” becomes “the Flag of the United States,” so that immigrants would know which flag it meant.", "«my Flag» («mi bandera») pasa a ser «the Flag of the United States», para que los inmigrantes supieran de qué bandera se trataba.")),
                    ("1924", T("“of America” is added.", "Se añade «of America».")),
                    ("1942", T("Congress makes the Pledge official in the Flag Code.", "El Congreso hace oficial el Juramento en el Código de la Bandera.")),
                    ("1954", T("On June 14, Flag Day, Congress adds “under God.”", "El 14 de junio, Día de la Bandera, el Congreso añade «under God» («bajo Dios»)."))])),
            ("saludo", T("From the raised arm to the hand on the heart", "Del brazo extendido a la mano en el corazón"),
             p(T("At first, the Pledge was said with the <strong>Bellamy salute</strong>: the right arm stretched out toward the flag. In the 1930s, that gesture looked too much like the salute of Nazi Germany and Fascist Italy. In December 1942, in the middle of World War II, Congress changed the rule: the Pledge is said with the <strong>right hand over the heart</strong>.",
                   "Al principio, el Juramento se decía con el <strong>saludo de Bellamy</strong>: el brazo derecho extendido hacia la bandera. En los años treinta, ese gesto se parecía demasiado al saludo de la Alemania nazi y de la Italia fascista. En diciembre de 1942, en plena Segunda Guerra Mundial, el Congreso cambió la regla: el Juramento se dice con la <strong>mano derecha sobre el corazón</strong>.")) +
             tabla(T("How to say the Pledge today (4 U.S.C. § 4)", "Cómo se dice el Juramento hoy (4 U.S.C. § 4)"), [T("Who", "Quién"), T("What to do", "Qué hacer")],
                   [[T("Civilians", "Civiles"), T("Stand facing the flag with the right hand over the heart. Men remove their hat, unless it is religious, and hold it at the left shoulder.", "De pie, mirando a la bandera, con la mano derecha sobre el corazón. Los hombres se quitan el sombrero, salvo si es religioso, y lo sostienen a la altura del hombro izquierdo.")],
                    [T("Persons in uniform", "Personas de uniforme"), T("Remain silent, face the flag, and give the military salute.", "Guardan silencio, miran a la bandera y hacen el saludo militar.")],
                    [T("Veterans and military not in uniform", "Veteranos y militares sin uniforme"), T("May give the military salute.", "Pueden hacer el saludo militar.")]])),
            ("barnette", T("Can someone be forced to say it? The Barnette case", "¿Se puede obligar a alguien a recitarlo? El caso Barnette"),
             p(T("In 1942, West Virginia required all students to salute the flag and say the Pledge every day. Those who refused could be expelled. Marie and Gathie Barnette, two sisters who were Jehovah’s Witnesses, refused: their religion did not allow them to salute an image. They were expelled from school, and their family sued.",
                   "En 1942, Virginia Occidental obligó a todos los estudiantes a saludar a la bandera y decir el Juramento cada día. A quien se negara lo podían expulsar. Marie y Gathie Barnette, dos hermanas testigos de Jehová, se negaron: su religión no les permitía saludar a una imagen. Las expulsaron de la escuela y su familia demandó."),
               T("Three years earlier, in 1940, the Supreme Court had said that schools could require the salute (<em>Minersville School District v. Gobitis</em>). But on <strong>June 14, 1943</strong>, precisely on Flag Day, it changed its mind. In <em>West Virginia State Board of Education v. Barnette</em>, it decided 6 to 3 that the First Amendment protects people from being <strong>forced to say what they do not believe</strong>. Justice Robert H. Jackson wrote:",
                 "Tres años antes, en 1940, el Tribunal Supremo había dicho que las escuelas podían exigir el saludo (<em>Minersville School District v. Gobitis</em>). Pero el <strong>14 de junio de 1943</strong>, justo el Día de la Bandera, cambió de opinión. En <em>West Virginia State Board of Education v. Barnette</em> decidió, 6 votos contra 3, que la Primera Enmienda protege a las personas de ser <strong>obligadas a decir lo que no creen</strong>. El juez Robert H. Jackson escribió:")) +
             B.foto("escena-barnette.webp",
                    T("A 1940s classroom: the students stand facing the flag while two girls stay seated at their desks, calm and serious.",
                      "Un aula de los años cuarenta: los estudiantes están de pie mirando a la bandera, mientras dos niñas siguen sentadas en sus pupitres, tranquilas y serias."),
                    T("Two students who would not salute, West Virginia, 1942 (illustration).", "Dos alumnas que no quisieron saludar, Virginia Occidental, 1942 (ilustración).")) +
             cita("“If there is any fixed star in our constitutional constellation, it is that no official, high or petty, can prescribe what shall be orthodox in politics, nationalism, religion, or other matters of opinion or force citizens to confess by word or act their faith therein.”",
                  "«Si hay alguna estrella fija en nuestra constelación constitucional, es que ningún funcionario, alto o bajo, puede prescribir qué es lo correcto en política, nacionalismo, religión u otras cuestiones de opinión, ni obligar a los ciudadanos a confesar con palabras o actos su fe en ello».",
                  T("Justice Robert H. Jackson, <em>West Virginia State Board of Education v. Barnette</em>, 1943", "Juez Robert H. Jackson, <em>West Virginia State Board of Education v. Barnette</em>, 1943")) +
             caja("dato", T("And today?", "¿Y hoy?"),
                  p(T("In public schools and in public events, anyone may stand in respectful silence or remain seated during the Pledge. Many people say it with pride; others, for religious or personal reasons, prefer not to. Both choices are protected by the same First Amendment. Notice the image Jackson chose: a “fixed star” in a constellation, the same idea as the flag of 1777.",
                      "En las escuelas públicas y en los actos públicos, cualquier persona puede quedarse de pie en silencio respetuoso o permanecer sentada durante el Juramento. Muchas personas lo dicen con orgullo; otras, por motivos religiosos o personales, prefieren no hacerlo. La misma Primera Enmienda protege las dos opciones. Fíjese en la imagen que eligió Jackson: una «estrella fija» en una constelación, la misma idea de la bandera de 1777.")))),
        ],
        recuerda=[T("Francis Bellamy wrote the Pledge in 1892; “under God” was added in 1954.", "Francis Bellamy escribió el Juramento en 1892; «under God» se añadió en 1954."),
                  T("Since December 1942, it is said with the right hand over the heart, not with the arm raised.", "Desde diciembre de 1942 se dice con la mano derecha sobre el corazón, no con el brazo extendido."),
                  T("Veterans and military not in uniform may give the military salute.", "Los veteranos y los militares sin uniforme pueden hacer el saludo militar."),
                  T("<em>Barnette</em> (June 14, 1943): no one can be forced to say the Pledge or salute the flag.", "<em>Barnette</em> (14 de junio de 1943): nadie puede ser obligado a decir el Juramento ni a saludar a la bandera.")],
        preguntas=[
            Q(T("Who wrote the Pledge of Allegiance?", "¿Quién escribió el Juramento de Lealtad?"),
              [T("Francis Scott Key", "Francis Scott Key"), T("Francis Bellamy", "Francis Bellamy"), T("Robert H. Jackson", "Robert H. Jackson"), T("William Driver", "William Driver")], 1,
              T("He was a Baptist minister.", "Era un pastor bautista."),
              T("Francis Bellamy wrote it in 1892 for the 400th anniversary of Columbus’s arrival. Key wrote the anthem.", "Francis Bellamy lo escribió en 1892 para los 400 años de la llegada de Colón. Key escribió el himno.")),
            Q(T("When were the words “under God” added to the Pledge?", "¿Cuándo se añadieron al Juramento las palabras «under God»?"),
              [T("In 1892", "En 1892"), T("In 1923", "En 1923"), T("In 1942", "En 1942"), T("In 1954", "En 1954")], 3,
              T("It was during the 1950s.", "Fue en los años cincuenta."),
              T("Congress added “under God” on June 14, 1954, Flag Day.", "El Congreso añadió «under God» el 14 de junio de 1954, Día de la Bandera.")),
            Q(T("Why was the Bellamy salute replaced in 1942?", "¿Por qué se sustituyó el saludo de Bellamy en 1942?"),
              [T("Because it looked like the Nazi and Fascist salute", "Porque se parecía al saludo nazi y fascista"), T("Because the Supreme Court prohibited it", "Porque el Tribunal Supremo lo prohibió"), T("Because Francis Bellamy asked for it", "Porque Francis Bellamy lo pidió"), T("Because veterans preferred the military salute", "Porque los veteranos preferían el saludo militar")], 0,
              T("Think about World War II.", "Piense en la Segunda Guerra Mundial."),
              T("The raised arm looked too much like the salute of Nazi Germany and Fascist Italy, so Congress changed it to the hand over the heart.", "El brazo extendido se parecía demasiado al saludo de la Alemania nazi y la Italia fascista, y el Congreso lo cambió por la mano sobre el corazón.")),
            Q(T("What did the Supreme Court decide in <em>West Virginia v. Barnette</em> (1943)?", "¿Qué decidió el Tribunal Supremo en <em>West Virginia v. Barnette</em> (1943)?"),
              [T("That schools may expel students who do not salute", "Que las escuelas pueden expulsar a quien no saluda"), T("That the Pledge must be said in English", "Que el Juramento debe decirse en inglés"), T("That no one can be forced to salute the flag or say the Pledge", "Que nadie puede ser obligado a saludar a la bandera ni a decir el Juramento"), T("That “under God” must be removed", "Que hay que quitar «under God»")], 2,
              T("The Barnette sisters won.", "Las hermanas Barnette ganaron."),
              T("The Court decided that the First Amendment protects people from being forced to say what they do not believe, including the Pledge.", "El Tribunal decidió que la Primera Enmienda protege a las personas de ser obligadas a decir lo que no creen, incluido el Juramento.")),
            Q(T("How should a veteran who is not in uniform honor the flag during the Pledge?", "¿Cómo puede honrar a la bandera durante el Juramento un veterano que no está de uniforme?"),
              [T("Only by sitting in silence", "Solo sentándose en silencio"), T("By giving the military salute", "Haciendo el saludo militar"), T("By raising the right arm", "Extendiendo el brazo derecho"), T("By kneeling", "Arrodillándose")], 1,
              T("It is a recent change in the law.", "Es un cambio reciente de la ley."),
              T("Veterans and members of the armed forces who are not in uniform may give the military salute. They may also put the hand over the heart.", "Los veteranos y los miembros de las fuerzas armadas sin uniforme pueden hacer el saludo militar. También pueden poner la mano sobre el corazón.")),
            Q(T("Which amendment protected the Barnette sisters?", "¿Qué enmienda protegió a las hermanas Barnette?"),
              [T("The First Amendment", "La Primera Enmienda"), T("The Second Amendment", "La Segunda Enmienda"), T("The Fifth Amendment", "La Quinta Enmienda"), T("The Nineteenth Amendment", "La Decimonovena Enmienda")], 0,
              T("It protects freedom of speech and of religion.", "Protege la libertad de expresión y de religión."),
              T("The First Amendment protects freedom of speech and religion; it also protects the right not to speak.", "La Primera Enmienda protege la libertad de expresión y de religión; también protege el derecho a no hablar.")),
        ])


# ---------------------------------------------------------------- Capítulo 4
def cap4():
    return dict(
        n=4,
        titulo=T("Raising and lowering the flag", "Izar y arriar la bandera"),
        desc=T("What the Flag Code is, when to fly the flag, how to raise it and lower it, how to salute it, and what “half-staff” means.",
               "Qué es el Código de la Bandera, cuándo se pone la bandera, cómo se iza y se arría, cómo se saluda y qué quiere decir «a media asta»."),
        secciones=[
            ("codigo", T("What is the Flag Code?", "¿Qué es el Código de la Bandera?"),
             p(T("The <strong>Flag Code</strong> is a set of rules on how to display and respect the flag. Congress approved it on June 22, 1942, based on rules that veterans’ groups had written in 1923. Today it is in Title 4 of the United States Code, sections 5 to 10.",
                   "El <strong>Código de la Bandera</strong> (<em>Flag Code</em>) es un conjunto de reglas sobre cómo mostrar y respetar la bandera. El Congreso lo aprobó el 22 de junio de 1942, a partir de unas reglas que habían escrito grupos de veteranos en 1923. Hoy está en el título 4 del Código de los Estados Unidos, secciones 5 a 10.")) +
             caja("ojo", T("A guide, not a criminal law", "Una guía, no una ley penal"),
                  p(T("The Flag Code says what people <strong>should</strong> do. It is a guide of respect: it has <strong>no penalties</strong> for civilians who do not follow it. No one goes to jail for hanging the flag the wrong way. (The armed forces and some government offices have their own mandatory rules.)",
                      "El Código de la Bandera dice lo que las personas <strong>deberían</strong> hacer. Es una guía de respeto: <strong>no tiene castigos</strong> para los civiles que no la siguen. Nadie va a la cárcel por colgar la bandera al revés. (Las fuerzas armadas y algunas oficinas del gobierno tienen sus propias reglas obligatorias.)")))),
            ("cuando", T("When to fly the flag", "Cuándo se pone la bandera"),
             ul([T("<strong>From sunrise to sunset.</strong> That is the custom on buildings and on flagpoles outdoors.", "<strong>De la salida a la puesta del sol.</strong> Es la costumbre en edificios y en mástiles al aire libre."),
                 T("<strong>At night, only if it is lit.</strong> It may stay up 24 hours if it is properly illuminated.", "<strong>De noche, solo si está iluminada.</strong> Puede quedarse 24 horas si tiene buena iluminación."),
                 T("<strong>Not in bad weather</strong>, unless it is an all-weather flag.", "<strong>No con mal tiempo</strong>, salvo que sea una bandera para todo clima."),
                 T("<strong>Every day</strong>, and especially on holidays such as New Year’s Day, Inauguration Day, Memorial Day, Flag Day, Independence Day, Labor Day, Constitution Day (September 17), Veterans Day, and Thanksgiving.", "<strong>Todos los días</strong>, y sobre todo en fechas como Año Nuevo, el día de la toma de posesión, el Día de los Caídos, el Día de la Bandera, el Día de la Independencia, el Día del Trabajo, el Día de la Constitución (17 de septiembre), el Día de los Veteranos y el Día de Acción de Gracias.")])),
            ("izar", T("Raising and lowering", "Izar y arriar"),
             p(T("<strong>Izar</strong> means to raise the flag up the staff, and <strong>arriar</strong>, to lower it. The Flag Code gives a simple rule: the flag should be <strong>hoisted briskly</strong> and <strong>lowered ceremoniously</strong>, that is, slowly and with respect. When it comes down, someone should receive it in their arms so it does not touch the ground.",
                   "<strong>Izar</strong> es subir la bandera por el asta, y <strong>arriar</strong>, bajarla. El Código de la Bandera da una regla sencilla: la bandera se <strong>iza con energía</strong> y se <strong>arría con ceremonia</strong>, es decir, despacio y con respeto. Al bajarla, alguien debe recibirla en los brazos para que no toque el suelo.")) +
             B.foto("escena-izamiento.webp",
                    T("At sunrise, two adults raise the flag on a flagpole in front of a school building, while a small group watches with their hands over their hearts.",
                      "Al amanecer, dos adultos izan la bandera en el mástil frente a un edificio escolar, mientras un grupo pequeño observa con la mano sobre el corazón."),
                    T("Raising the flag at sunrise (illustration).", "Izando la bandera al amanecer (ilustración).")) +
             tabla(T("What to do when the flag is raised or lowered, or when it passes by in a parade", "Qué hacer cuando se iza o se arría la bandera, o cuando pasa en un desfile"), [T("Who", "Quién"), T("What to do", "Qué hacer")],
                   [[T("Civilians", "Civiles"), T("Face the flag, stand at attention with the right hand over the heart. Men remove their hat.", "Mirar a la bandera, de pie y firmes, con la mano derecha sobre el corazón. Los hombres se quitan el sombrero.")],
                    [T("Persons in uniform", "Personas de uniforme"), T("Military salute.", "Saludo militar.")],
                    [T("Veterans and military not in uniform", "Veteranos y militares sin uniforme"), T("May give the military salute.", "Pueden hacer el saludo militar.")]]) +
             caja("dato", T("And during the national anthem?", "¿Y durante el himno nacional?"),
                  p(T("The same: stand facing the flag with the hand over the heart. If there is no flag, face the music.", "Lo mismo: de pie, mirando a la bandera, con la mano sobre el corazón. Si no hay bandera, se mira hacia donde suena la música.")))),
            ("media", T("Half-staff", "A media asta"),
             p(T("A flag at <strong>half-staff</strong> is a sign of mourning: the country or the state honors someone who has died. It is not lowered directly: first it is raised to the top for an instant, and then lowered to the middle of the staff. At the end of the day, it is raised to the top again before it is lowered. (On ships it is called <em>half-mast</em>.)",
                   "Una bandera <strong>a media asta</strong> es una señal de duelo: el país o el estado honra a alguien que ha muerto. No se baja directamente: primero se iza hasta arriba un instante y después se baja hasta la mitad del asta. Al final del día, se vuelve a subir hasta arriba antes de arriarla. (En inglés se dice <em>half-staff</em>; en los barcos, <em>half-mast</em>.)")) +
             B.media_asta() +
             tabla(T("Who orders the flag to half-staff, and for how long (4 U.S.C. § 7(m))", "Quién manda poner la bandera a media asta y por cuánto tiempo (4 U.S.C. § 7(m))"), [T("Occasion", "Ocasión"), T("How long", "Cuánto tiempo")],
                   [[T("Death of the President or a former President", "Muerte del presidente o de un expresidente"), T("30 days", "30 días")],
                    [T("Death of the Vice President, the Chief Justice, or the Speaker of the House", "Muerte del vicepresidente, del presidente del Tribunal Supremo o del presidente de la Cámara"), T("10 days", "10 días")],
                    [T("Death of a member of Congress", "Muerte de un miembro del Congreso"), T("The day of death and the next day", "El día de la muerte y el día siguiente")],
                    [T("Memorial Day (last Monday in May)", "Día de los Caídos (último lunes de mayo)"), T("Until noon; then it is raised to the top", "Hasta el mediodía; después se sube hasta arriba")],
                    [T("Other cases", "Otros casos"), T("When the President orders it by proclamation, or the governor of a state for that state", "Cuando lo ordena el presidente por proclamación, o el gobernador de un estado para ese estado")]]) +
             B.foto("escena-media-asta.webp",
                    T("The flag at half-staff in front of a city hall on a gray morning, with a few people walking by.",
                      "La bandera a media asta frente a un ayuntamiento en una mañana gris, con algunas personas que pasan."),
                    T("A flag at half-staff (illustration).", "Una bandera a media asta (ilustración).")) +
             caja("dato", T("Why only until noon on Memorial Day?", "¿Por qué solo hasta el mediodía el Día de los Caídos?"),
                  p(T("In the morning the country remembers those who died serving in the armed forces. At noon the flag goes up to the top: the nation is still standing, and their sacrifice was not in vain.",
                      "Por la mañana, el país recuerda a quienes murieron sirviendo en las fuerzas armadas. Al mediodía la bandera sube hasta arriba: la nación sigue en pie y su sacrificio no fue en vano.")))),
        ],
        recuerda=[T("The Flag Code (1942) is a guide of respect; it has no penalties for civilians.", "El Código de la Bandera (1942) es una guía de respeto; no tiene castigos para los civiles."),
                  T("The flag is flown from sunrise to sunset; at night only if it is lit.", "La bandera se pone de la salida a la puesta del sol; de noche, solo si está iluminada."),
                  T("It is hoisted briskly and lowered ceremoniously, without touching the ground.", "Se iza con energía y se arría con ceremonia, sin que toque el suelo."),
                  T("To put it at half-staff, it is first raised to the top for an instant. On Memorial Day, only until noon.", "Para ponerla a media asta, primero se sube hasta arriba un instante. El Día de los Caídos, solo hasta el mediodía.")],
        preguntas=[
            Q(T("What happens to a civilian who does not follow the Flag Code?", "¿Qué le pasa a un civil que no sigue el Código de la Bandera?"),
              [T("A fine of $100", "Una multa de 100 dólares"), T("Up to one year in jail", "Hasta un año de cárcel"), T("Nothing: the Code is a guide and has no penalties", "Nada: el Código es una guía y no tiene castigos"), T("The loss of the right to vote", "La pérdida del derecho al voto")], 2,
              T("The Code uses the word “should.”", "El Código usa la palabra «debería»."),
              T("The Flag Code is a guide of respect for civilians; it does not set any penalty.", "El Código de la Bandera es una guía de respeto para los civiles; no fija ningún castigo.")),
            Q(T("According to the Flag Code, how is the flag raised and lowered?", "Según el Código de la Bandera, ¿cómo se iza y se arría la bandera?"),
              [T("Raised slowly, lowered quickly", "Se iza despacio y se arría rápido"), T("Raised briskly, lowered ceremoniously", "Se iza con energía y se arría con ceremonia"), T("Both slowly", "Las dos cosas despacio"), T("Both quickly", "Las dos cosas rápido")], 1,
              T("Going up shows energy; coming down shows respect.", "Al subir se muestra energía; al bajar, respeto."),
              T("The Code says: hoisted briskly and lowered ceremoniously.", "El Código dice: se iza con energía y se arría con ceremonia.")),
            Q(T("When may the flag stay up at night?", "¿Cuándo puede quedarse la bandera de noche?"),
              [T("Never", "Nunca"), T("Only on July 4", "Solo el 4 de julio"), T("Only on government buildings", "Solo en edificios del gobierno"), T("When it is properly lit", "Cuando está bien iluminada")], 3,
              T("Think about seeing it in the dark.", "Piense en verla en la oscuridad."),
              T("The custom is from sunrise to sunset, but it may be flown 24 hours if it is properly illuminated.", "La costumbre es de la salida a la puesta del sol, pero puede estar 24 horas si está bien iluminada.")),
            Q(T("What is the first step to put the flag at half-staff?", "¿Cuál es el primer paso para poner la bandera a media asta?"),
              [T("Raise it to the top for an instant", "Subirla hasta arriba un instante"), T("Fold it in a triangle", "Doblarla en triángulo"), T("Raise it directly to the middle", "Subirla directamente hasta la mitad"), T("Wait until noon", "Esperar al mediodía")], 0,
              T("Look at the diagram of the three flagpoles.", "Mire el diagrama de los tres mástiles."),
              T("It is first hoisted to the peak for an instant and then lowered to half-staff.", "Primero se iza hasta arriba un instante y después se baja hasta la mitad del asta.")),
            Q(T("On Memorial Day, how long does the flag stay at half-staff?", "El Día de los Caídos, ¿cuánto tiempo está la bandera a media asta?"),
              [T("All day", "Todo el día"), T("30 days", "30 días"), T("Until noon", "Hasta el mediodía"), T("From noon to sunset", "Del mediodía a la puesta del sol")], 2,
              T("Then it goes up to the top.", "Después sube hasta arriba."),
              T("On Memorial Day the flag is at half-staff until noon; then it is raised to the top of the staff.", "El Día de los Caídos, la bandera está a media asta hasta el mediodía; después se sube hasta lo más alto del asta.")),
            Q(T("For how many days is the flag at half-staff after the death of a President?", "¿Cuántos días está la bandera a media asta tras la muerte de un presidente?"),
              [T("1 day", "1 día"), T("10 days", "10 días"), T("15 days", "15 días"), T("30 days", "30 días")], 3,
              T("It is the longest period in the Code.", "Es el período más largo del Código."),
              T("For the death of a President or former President, the flag is at half-staff for 30 days.", "Por la muerte de un presidente o expresidente, la bandera está a media asta 30 días.")),
        ])
