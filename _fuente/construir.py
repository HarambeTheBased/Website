#!/usr/bin/env python3
"""Generador de la web. Uso:  python3 _fuente/construir.py
Lee _fuente/paginas y _fuente/articulos y escribe los .html, sitemap.xml y rss.xml en la raíz.
Solo necesita Python 3 (sin instalar nada). Guía: _fuente/LEEME.md"""
import glob, html, json, os, re, datetime
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
URL = 'https://antoniogaitanabogados.com/'
TEL, TELV = '+34671398925', '671 39 89 25'
WA = 'https://wa.me/34671398925'
MAIL = 'contacto@antoniogaitanabogados.com'
HOY = datetime.date.today().isoformat()
e = lambda s: html.escape(s, quote=True)
plano = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

# ---------- Normativa: [[CP 147.1]] -> enlace al BOE consolidado ----------
LEYES = {
 'CP': ('BOE-A-1995-25444', 'Código Penal', 'a'), 'LECrim': ('BOE-A-1882-6036', 'Ley de Enjuiciamiento Criminal', 'a'),
 'LEC': ('BOE-A-2000-323', 'Ley de Enjuiciamiento Civil', 'a'), 'CC': ('BOE-A-1889-4763', 'Código Civil', 'art'),
 'LAU': ('BOE-A-1994-26003', 'Ley de Arrendamientos Urbanos', 'a'), 'LH': ('BOE-A-1946-2453', 'Ley Hipotecaria', 'a'),
 'LRCSCVM': ('BOE-A-2004-18911', 'Ley sobre responsabilidad civil y seguro en la circulación', 'a'),
 'RGC': ('BOE-A-2003-23514', 'Reglamento General de Circulación', 'a'), 'LAJG': ('BOE-A-1996-750', 'Ley de Asistencia Jurídica Gratuita', 'a'),
 'LO 1/2004': ('BOE-A-2004-21760', 'Ley Orgánica de medidas contra la violencia de género', 'a'),
 'LO 1/2025': ('BOE-A-2025-76', 'Ley Orgánica de eficiencia del Servicio Público de Justicia', 'a'),
 'CE': ('BOE-A-1978-31229', 'Constitución Española', 'a'), 'LO 6/1984': ('BOE-A-1984-11620', 'Ley Orgánica reguladora del Habeas Corpus', ''), 'RDL 6/2012': ('BOE-A-2012-3394', 'Real Decreto-ley de protección de deudores hipotecarios (Código de Buenas Prácticas)', 'a'), 'Ley 10/2012': ('BOE-A-2012-14301', 'Ley de tasas judiciales', 'a'), 'Ley 35/2015': ('BOE-A-2015-10197', 'Ley de valoración de daños en accidentes de circulación', ''),
 'RDL 29/2026': ('BOE-A-2026-20823', 'Real Decreto-ley 29/2026, de medidas de vivienda', 'a'),
 'Ley 5/2019': ('BOE-A-2019-3814', 'Ley reguladora de los contratos de crédito inmobiliario', 'ar-'), 'TRLGDCU': ('BOE-A-2007-20555', 'Ley General para la Defensa de los Consumidores y Usuarios', 'a'), 'LITPAJD': ('BOE-A-1993-25359', 'Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados', 'a'),
 'LO 1/2026': ('BOE-A-2026-7966', 'Ley Orgánica en materia de multirreincidencia', ''),
}
def ley(m):
    clave, art, txt = m[1], m[2], m[3]
    id_, nom, pre = LEYES[clave]; USADAS.setdefault(clave, set())
    if not art: return f'<a class="ley" href="https://www.boe.es/buscar/act.php?id={id_}" rel="noopener">{txt or clave}</a>'
    n = re.match(r'(\d+)((?: ?(?:bis|ter|quater))?)', art); base = n[1] + n[2].replace(' ', '')
    if clave == 'LEC' and base == '439bis': base = '4-5'
    if clave == 'LECrim' and 800 <= int(n[1]) <= 803: pre = 'as'
    USADAS[clave].add((int(n[1]), n[1] + n[2], pre + base))
    return f'<a class="ley" href="https://www.boe.es/buscar/act.php?id={id_}#{pre}{base}" rel="noopener" title="{nom}, texto consolidado en el BOE">{txt or "art. " + art + " " + clave}</a>'
# ---------- Jurisprudencia: {{210/2017}} ----------
_PJ = 'https://www.poderjudicial.es/cgpj/es/Poder-Judicial/Tribunal-Supremo/'
JUR = {
 '210/2017': ('STS 210/2017', 'Sala Segunda (Pleno), 28 de marzo de 2017. Negarse a la segunda prueba de alcoholemia es delito.', _PJ + 'Oficina-de-Comunicacion/Archivo-de-notas-de-prensa/El-Tribunal-Supremo-establece-que-negarse-a-la-segunda-prueba-de-alcoholemia-tras-dar-positivo-en-la-primera-es-delito-'),
 '369/2017': ('STS 369/2017', 'Sala Segunda (Pleno), 22 de mayo de 2017. Conducir sin haber obtenido nunca permiso es delito, sin necesidad de peligro concreto.', _PJ + 'Oficina-de-Comunicacion/Archivo-de-notas-de-prensa/El-Tribunal-Supremo-establece-que-conducir-sin-haber-obtenido-nunca-el-carne-es-delito'),
 '677/2018': ('STS 677/2018', 'Sala Segunda (Pleno), 20 de diciembre de 2018, ECLI:ES:TS:2018:4353. Agresiones recíprocas en la pareja.', 'https://www.abogacia.es/actualidad/noticias/ts-cualquier-agresion-de-un-hombre-a-una-mujer-en-la-relacion-de-pareja-o-ex-pareja-es-violencia-de-genero/'),
 '324/2017': ('STS 324/2017', 'Sala Segunda (Pleno), 8 de mayo de 2017, ECLI:ES:TS:2017:1647. Requisitos del delito de acoso.', _PJ + 'Noticias-Judiciales/El-Tribunal-Supremo-establece-que-el-delito-de--stalking--requiere-continuidad-en-el-tiempo-y-alterar-los-habitos-de-la-victima'),
 '527/2002': ('STS 527/2002', 'Sala Segunda, 14 de mayo de 2002. Los puntos de sutura son tratamiento quirúrgico.', 'https://vlex.es/vid/lesiones-aplicacion-simultanea-ba-15056126'),
 'pleno2008': ('Acuerdo del Pleno de la Sala Segunda de 25 de noviembre de 2008', 'El consentimiento de la mujer no excluye la punibilidad del quebrantamiento (recogido en la SAP Alicante 195/2014).', 'https://www.iberley.es/jurisprudencia/sentencia-penal-n-195-2014-ap-alicante-sec-1-rec-106-2014-07-03-2014-14316861'),
 '21/2018': ('STC 21/2018', 'Sala Primera, 5 de marzo de 2018, ECLI:ES:TC:2018:21. Acceso del detenido a los elementos esenciales de las actuaciones.', 'https://boe.es/boe/dias/2018/04/13/pdfs/BOE-A-2018-5048.pdf'),
 '26/2025': ('STC 26/2025', 'Pleno, 29 de enero de 2025, ECLI:ES:TC:2025:26. Anula requisitos previos impuestos a grandes tenedores.', 'https://boe.es/boe/dias/2025/02/28/pdfs/BOE-A-2025-4079.pdf'),
 '35/2021': ('STS 35/2021', 'Sala Primera (Pleno), 27 de enero de 2021, ECLI:ES:TS:2021:61. Reparto de los gastos: registro, gestoría y tasación íntegros, y mitad de la notaría.', 'https://www.iberley.es/jurisprudencia/ecli-es-ts-2021-61-48145065'),
 '857/2024': ('STS 857/2024', 'Sala Primera (Pleno), 14 de junio de 2024, ECLI:ES:TS:2024:3076. Inicio del plazo para reclamar la devolución.', _PJ + 'Oficina-de-Comunicacion/Notas-de-prensa/El-Tribunal-Supremo-comparte-el-criterio-del-TJUE-sobre-el-plazo-de-prescripcion-de-la-reclamacion-de-los-gastos-hipotecarios-indebidos'),
 '312/2026': ('STS 312/2026', 'Sala Primera, 25 de febrero de 2026, ECLI:ES:TS:2026:752. Ni la sentencia colectiva de 2015 ni las noticias hacen correr el plazo (analizada en Economist & Jurist).', 'https://www.economistjurist.es/actualidad-juridica/jurisprudencia/la-imprescriptibilidad-practica-de-la-restitucion-de-gastos-hipotecarios-y-la-autonomia-de-la-accion-individual/'),
 '725/2018': ('STS 725/2018', 'Sala Primera (Pleno), 19 de diciembre de 2018, ECLI:ES:TS:2018:4236. Intereses desde la fecha de cada pago.', 'https://www.iberley.es/jurisprudencia/ecli-es-ts-2018-4236-47831613'),
 '662/2019': ('STS 662/2019', 'Sala Primera (Pleno), 12 de diciembre de 2019, ECLI:ES:TS:2019:3911. Se puede reclamar aunque el préstamo esté extinguido.', 'https://www.iberley.es/jurisprudencia/ecli-es-ts-2019-3911-48124488'),
 'costas': ('doctrina del Pleno sobre costas', 'Sala Primera (Pleno), diciembre de 2025, tras la STC 121/2025. Costas al banco en litigios por cláusulas abusivas.', _PJ + 'Noticias-Judiciales/El-Tribunal-Supremo-resuelve-que-se-impongan-las-costas-al-banco-cuando-se-estime-un-recurso-de-apelacion-del-consumidor-en-procesos-por-clausulas-abusivas'),
 '816/2023': ('STS 816/2023', 'Sala Primera, 29 de mayo de 2023. Pautas para valorar la comisión de apertura, reiteradas en 2025 (reseña en la Universidad de Salamanca).', 'https://revistas.usal.es/cuatro/index.php/ais/article/download/31859/29753/118950'),
 '257/2013': ('STS 257/2013', 'Sala Primera, 29 de abril de 2013, ECLI:ES:TS:2013:2246. La custodia compartida no es excepcional.', 'https://www.iberley.es/jurisprudencia/guarda-custodia-compartida-interes-menores-sentencia-civil-n-257-2013-ts-sala-civil-sec-1-rec-2525-2011-29-04-2013-11970411'),
}
def jur(m):
    k = m[1]; JUSADA.append(k) if k not in JUSADA else None
    return f'<a class="ley" href="{JUR[k][2]}" rel="noopener">{m[2] or JUR[k][0]}</a>'
USADAS, JUSADA = {}, []
def macros(t):
    t = re.sub(r'\[\[(' + '|'.join(sorted(map(re.escape, LEYES), key=len, reverse=True)) + r')(?: ([\d][^\]|]*))?(?:\|([^\]]+))?\]\]', ley, t)
    return re.sub(r'\{\{([^}|]+)(?:\|([^}]+))?\}\}', jur, t)
def fuentes():
    if not any(USADAS.values()) and not JUSADA: return ''
    return '<p class="aviso-g">Información general: no sustituye al estudio de tu caso.</p>'

# ---------- Navegación ----------
PENAL = [('derecho-penal', 'Asistencia penal'), ('asistencia-detenido-juicio-rapido', 'Detención y juicio rápido'), ('alcoholemia-delitos-trafico', 'Alcoholemia y tráfico'), ('violencia-de-genero', 'Violencia de género'), ('delito-lesiones', 'Lesiones'), ('hurto-robo', 'Hurto y robo'), ('amenazas-coacciones-acoso', 'Amenazas, coacciones y acoso'), ('quebrantamiento-orden-alejamiento', 'Quebrantamiento')]
CIVIL = [('desahucios', 'desahucios', 'Desahucios'), ('gastos', 'gastos-hipoteca', 'Gastos de hipoteca'), ('fincas', 'regularizacion-de-fincas', 'Regularización de fincas'), ('reclamar', 'reclamacion-de-deudas', 'Reclamar una deuda'), ('gestion', 'gestion-de-deudas', 'Negociar mis deudas')]
CATS = {'familia': 'Familia', 'vivienda': 'Vivienda y fincas', 'deudas': 'Deudas', 'penal': 'Penal', 'herencias': 'Herencias', 'contratos': 'Contratos y daños', 'english': 'English'}
SERV = {'familia': ('derechoFamilia', 'Derecho de familia'), 'vivienda': ('desahucios', 'Desahucios'), 'deudas': ('reclamacion-de-deudas', 'Reclamación de deudas'), 'penal': ('derecho-penal', 'Derecho penal'), 'herencias': ('regularizacion-de-fincas', 'Regularización de fincas'), 'contratos': ('servicios', 'Todos los servicios'), 'english': ('index-english', 'English-speaking lawyer')}
MESES = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
fechal = lambda f: f'{int(f[8:])} de {MESES[int(f[5:7])-1]} de {f[:4]}' if f else ''
ICO = {
 'tel': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.8a13 13 0 0 0 5.7 5.7L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
 'wa': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm0 18.2a8.200 8.200 0 0 1-4.200-1.150l-.3-.18-3.100.82.83-3-.2-.31A8.200 8.200 0 1 1 12 20.200zm4.500-6.140c-.25-.12-1.460-.72-1.690-.8-.23-.08-.39-.12-.55.12-.17.25-.64.8-.78.97-.14.160-.29.180-.54.060a6.700 6.700 0 0 1-3.370-2.940c-.25-.44.25-.41.73-1.360.080-.170.040-.31-.02-.43-.060-.12-.55-1.330-.76-1.820-.2-.48-.4-.41-.55-.42h-.47c-.16 0-.43.060-.65.31-.23.25-.86.84-.86 2.050s.88 2.380 1 2.540c.12.170 1.730 2.640 4.200 3.700 1.560.67 2.170.73 2.950.61.47-.070 1.460-.6 1.660-1.170.21-.58.21-1.070.14-1.170-.060-.110-.22-.170-.47-.290z"/></svg>',
}
def cabecera(act, en=False):
    li = lambda s, t: f'<li><a href="{s}.html"{" aria-current=page" if s == act else ""}>{t}</a></li>'
    a = ' class="activa"'
    return f'''<a class="saltar" href="#contenido">{"Skip to content" if en else "Saltar al contenido"}</a>
<header class="cab"><div class="env cab-in">
<a class="logo" href="index.html"><img src="img/logo-Antonio-Gaitan-abogados.svg" width="262" height="51" alt="Antonio Gaitán Abogados, inicio"></a>
<button class="menu-b" aria-expanded="false" aria-controls="menu"><span></span>Menú</button>
<nav id="menu" aria-label="Principal"><ul class="menu">
<li><a href="derechoFamilia.html"{" aria-current=page" if act == "derechoFamilia" else ""}>Familia</a></li>
<li class="sub"><button aria-expanded="false"{a if act in [c[1] for c in CIVIL] else ""}>Vivienda y dinero</button><ul>{"".join(li(s, t) for _, s, t in CIVIL)}</ul></li>
<li class="sub"><button aria-expanded="false"{a if act in [p[0] for p in PENAL] else ""}>Penal</button><ul>{"".join(li(s, t) for s, t in PENAL)}</ul></li>
<li><a href="blog.html"{" aria-current=page" if act == "blog" else ""}>Blog</a></li>
<li><a href="nosotros.html"{" aria-current=page" if act == "nosotros" else ""}>El despacho</a></li>
<li class="cta"><a class="btn" href="tel:{TEL}">{ICO["tel"]}{TELV}</a></li>
</ul></nav></div></header>'''
def pie():
    col = lambda t, L: f'<div><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{s}.html">{n}</a></li>' for s, n in L) + '</ul></div>'
    return f'''<footer class="pie"><svg class="pie-iso" viewBox="0 0 52 46" aria-hidden="true"><path d="m48.61 39.36-1.27-2.2-.04-.08-2.31-4-2.36-4.07-2.35-4.07L39 22.72 26 .22l-13 22.5-1.28 2.22-2.35 4.07-2.35 4.08-2.31 4-.05.06-1.77 3.07-2.89 5h52zm-8.39 1.8-2.36-4-.04-.08-2.37-4h-9.48l-2.36 4h9.52l.04.07 2.37 4H16.46l2.37-4 .04-.07 1.16-1.96 1.2-2.03L23.64 29l2.36-4 2.36 4h4.69l-2.4-4.07L26 17.1l-4.64 7.85-2.4 4.07-1.27 2.15-1.14 1.93-2.37 4-.04.06-2.36 4H7.04l2.3-4 .05-.07 2.3-4 2.36-4.07 1.3-2.23 1.05-1.84L26 8.34l9.6 16.6 1.06 1.84L37.95 29l2.35 4.08 2.3 4 .05.06 2.31 4z"/></svg><div class="env">
<div class="pie-a"><a class="pie-logo" href="index.html"><img src="img/logo-Antonio-Gaitan-abogados-footer.svg" width="262" height="51" alt="Antonio Gaitán Abogados, inicio" loading="lazy"></a>
<p class="pie-tel"><a href="tel:{TEL}">{TELV}</a></p><p class="pie-vias"><a href="{WA}" rel="noopener">{ICO["wa"]}WhatsApp</a><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div class="pie-in"><div><h2>Despacho</h2><address>C. Natalio Rivas, 15<br>Portal 1, 3.º, oficina 20<br>04770 Adra (Almería)</address><p><a href="https://www.google.com/maps/search/?api=1&amp;query=36.74887657059318%2C-3.017259925486763" rel="noopener">Cómo llegar</a></p><dl><div><dt>Lunes a jueves</dt><dd>9:00 a 18:30</dd></div><div><dt>Viernes</dt><dd>9:00 a 14:00</dd></div></dl></div>
{col("Civil y familia", [("derechoFamilia", "Derecho de familia")] + [(s, t) for _, s, t in CIVIL])}
{col("Penal", [("derecho-penal", "Asistencia penal"), ("asistencia-detenido-juicio-rapido", "Detención y juicio rápido"), ("alcoholemia-delitos-trafico", "Alcoholemia y tráfico"), ("delito-lesiones", "Lesiones"), ("violencia-de-genero", "Violencia de género")])}
{col("La web", [("nosotros", "Quién soy"), ("blog", "Blog"), ("preguntas-frecuentes", "Preguntas frecuentes"), ("contacto", "Contacto"), ("abogado-berja", "Abogado en Berja"), ("abogado-el-ejido", "Abogado en El Ejido"), ("index-english", "English")])}
</div><div class="pie-l"><p>© {HOY[:4]} Antonio Javier Gaitán Peña. Colegiado n.º 5113, Ilustre Colegio de la Abogacía de Almería</p><p><a href="avisolegal.html">Aviso legal</a><a href="politicaprotecciondatos.html">Privacidad</a><a href="politicadecookies.html">Cookies</a><button type="button" data-cookies>Configurar cookies</button></p></div></div></footer>
<nav class="barra" aria-label="Contacto rápido"><a href="tel:{TEL}">{ICO["tel"]}Llamar</a><a class="wa" href="{WA}" rel="noopener">{ICO["wa"]}<span>WhatsApp</span></a></nav>'''
AREAF = {'derechoFamilia': 'Familia', 'desahucios': 'Vivienda', 'gastos-hipoteca': 'Vivienda', 'regularizacion-de-fincas': 'Vivienda', 'reclamacion-de-deudas': 'Deudas', 'gestion-de-deudas': 'Deudas', 'familia': 'Familia', 'vivienda': 'Vivienda', 'deudas': 'Deudas', 'penal': 'Penal'}
def formulario(asunto='Consulta desde la web', area='', en=False):
    """Formulario de consulta. `area` deja marcado el tema de la página en la que está."""
    x = lambda es, ing: ing if en else es
    temas = [('Familia', 'Family'), ('Vivienda', 'Property'), ('Deudas', 'Debts'), ('Penal', 'Criminal'), ('Otro asunto', 'Something else')]
    tel = '+34 ' + TELV if en else TELV
    return f'''<section class="contacto" id="consulta"><div class="con-f"><img src="img/servicios/consulta.webp" srcset="img/servicios/consulta-720.webp 720w, img/servicios/consulta.webp 1300w" sizes="(max-width:900px) 100vw, 50vw" width="1300" height="1167" alt="" loading="lazy" decoding="async"></div><div class="env contacto-in"><div class="con-t"><h2>{x("Cuéntanos qué ha pasado", "Tell us what happened")}</h2>
<p>{x("¿Hay un plazo corriendo o alguien detenido? Llama, es más rápido que escribir.", "Is there a deadline, or is someone in custody? Please call, it is faster than writing.")}</p><a class="con-n" href="tel:{TEL}">{tel}</a><a class="con-w" href="{WA}" rel="noopener">{ICO["wa"]}{x("Escribir por WhatsApp", "Message us on WhatsApp")}</a></div>
<form class="hoja" action="https://formsubmit.co/{MAIL}" method="POST"><input type="hidden" name="_subject" value="{e(asunto)}"><input type="hidden" name="_template" value="table"><input type="hidden" name="_next" value="{URL}gracias.html"><input class="miel" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<fieldset><legend>{x("¿De qué se trata?", "What is it about?")}</legend><div class="temas">{"".join(f'<label><input type="radio" name="tema" value="{a}"{" checked" if a == area else ""}><span>{x(a, b)}</span></label>' for a, b in temas)}</div></fieldset>
<div class="tres"><div class="campo"><label for="f-nombre">{x("Tu nombre", "Your name")}</label><input id="f-nombre" type="text" name="nombre" autocomplete="name" required></div><div class="campo"><label for="f-tel">{x("Teléfono", "Phone")}</label><input id="f-tel" type="tel" name="telefono" autocomplete="tel" inputmode="tel"></div><div class="campo"><label for="f-mail">Email</label><input id="f-mail" type="email" name="email" autocomplete="email" required></div></div>
<p class="pista" id="f-uno" hidden>{x("Con el teléfono o el email nos basta para contestarte.", "A phone number or an email is enough for us to reply.")}</p>
<div class="campo"><label for="f-msg">{x("Qué ha pasado", "What happened")}</label><textarea id="f-msg" name="mensaje" rows="3" required aria-describedby="f-fecha"></textarea><p class="pista" id="f-fecha">{x("Si has recibido una carta o una notificación, dinos qué día te llegó.", "If you received a letter or a notice, tell us the date it arrived.")}</p></div>
<div class="envio"><div><div class="campo"><label class="ok"><input type="checkbox" name="privacidad" value="aceptada" required><span>{x('He leído la <a href="politicaprotecciondatos.html">política de privacidad</a>', 'I have read the <a href="politicaprotecciondatos.html">privacy policy</a>')}</span></label></div><p>{x(f"Antonio Javier Gaitán Peña tratará tus datos para responder a tu consulta. Puedes ejercer tus derechos en {MAIL}.", f"Antonio Javier Gaitán Peña will use your details to answer this enquiry. You can exercise your rights at {MAIL}.")}</p></div><button class="btn" type="submit">{x("Enviar consulta", "Send enquiry")}</button></div></form></div></section>'''

NEGOCIO = {'@type': 'LegalService', '@id': URL + '#despacho', 'name': 'Antonio Gaitán Abogados', 'url': URL, 'telephone': TEL, 'email': MAIL, 'image': URL + 'img/og.jpg', 'logo': URL + 'img/apple-touch-icon.png',
 'address': {'@type': 'PostalAddress', 'streetAddress': 'C. Natalio Rivas, 15, portal 1, 3.º, oficina 20', 'addressLocality': 'Adra', 'addressRegion': 'Almería', 'postalCode': '04770', 'addressCountry': 'ES'},
 'geo': {'@type': 'GeoCoordinates', 'latitude': 36.74887657059318, 'longitude': -3.017259925486763},
 'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday'], 'opens': '09:00', 'closes': '18:30'}, {'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'Friday', 'opens': '09:00', 'closes': '14:00'}],
 'areaServed': ['Adra', 'Berja', 'El Ejido', 'Roquetas de Mar', 'Dalías', 'Almería'], 'founder': {'@id': URL + '#antonio'}}
PERSONA = {'@type': 'Person', '@id': URL + '#antonio', 'name': 'Antonio Javier Gaitán Peña', 'jobTitle': 'Abogado', 'identifier': {'@type': 'PropertyValue', 'name': 'Número de colegiado', 'value': '5113'}, 'memberOf': {'@type': 'Organization', 'name': 'Ilustre Colegio de la Abogacía de Almería'}, 'url': URL + 'nosotros.html', 'worksFor': {'@id': URL + '#despacho'}}
def corta(d, n=158):
    if len(d) <= n: return d
    f = d[:n].rfind('. ')
    return d[:f + 1] if f > 90 else d[:n - 1].rsplit(' ', 1)[0].rstrip(',;:—-') + '…'
def tablas(h):
    """Añade a cada celda el título de su columna para apilar las tablas en el móvil."""
    def r(m):
        tb = m[0]; ths = [plano(x) for x in re.findall(r'<th[^>]*>(.*?)</th>', tb, flags=re.S)]
        filas = [len(re.findall(r'<td', f)) for f in re.findall(r'<tr[^>]*>.*?</tr>', tb, flags=re.S)]
        if not ths or max(filas, default=0) != len(ths): return tb
        def f(x):
            i = iter(ths); return re.sub(r'<td(?=[ >])', lambda _: f'<td data-l="{e(next(i, ""))}"', x[0])
        return re.sub(r'<tr[^>]*>.*?</tr>', f, tb, flags=re.S).replace('<table', '<table class="ap"', 1)
    return re.sub(r'<table.*?</table>', r, h, flags=re.S)
def pagina(slug, titulo, desc, cuerpo, act='', grafo=(), og='img/og.jpg', noindex=False, lang='es', clase='', tipo='website', extra=''):
    can = URL if slug == 'index' else f'{URL}{slug}.html'
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [NEGOCIO, PERSONA, *grafo]}, ensure_ascii=False, separators=(',', ':'))
    doc = f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8">{'<base href="/">' if slug == '404' else ''}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><meta name="description" content="{e(corta(desc))}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{can}"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">'}
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(corta(desc))}"><meta property="og:image" content="{URL}{og}"><meta property="og:url" content="{can}"><meta property="og:type" content="{tipo}"><meta property="og:site_name" content="Antonio Gaitán Abogados"><meta property="og:locale" content="{'en_GB' if lang == 'en' else 'es_ES'}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0F3B3A"><link rel="icon" href="img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/piazzolla.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/web.css"><script src="js/web.js" defer></script>{extra}
{'' if noindex else f'<script type="application/ld+json">{ld}</script>'}</head>
<body{f' class="{clase}"' if clase else ''}>{cabecera(act, lang == 'en')}
<main id="contenido">{tablas(cuerpo)}</main>{pie()}</body></html>'''
    open(os.path.join(RAIZ, slug + '.html'), 'w', encoding='utf8').write(doc)
    if not noindex: MAPA.append((can, META.get('fecha') or HOY))
MAPA, META = [], {}
def leer(f):
    t = open(f, encoding='utf8').read(); c, b = t.split('\n---\n', 1)
    m = dict(l.split(': ', 1) for l in c.splitlines() if ': ' in l); m['slug'] = os.path.basename(f)[:-5]; return m, b
def migas(L):
    v = '<nav class="migas" aria-label="Ruta"><ol>' + ''.join(f'<li><a href="{s}.html">{n}</a></li>' if s else f'<li aria-current="page">{n}</li>' for s, n in L) + '</ol></nav>'
    g = {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, **({'item': URL + ('' if s == 'index' else s + '.html')} if s else {})} for i, (s, n) in enumerate(L)]}
    return v, g
def anclas(t):
    L, u = [], set()
    def r(m):
        a, tx = m[1], plano(m[2]); i = re.search(r'id="([^"]+)"', a)
        k = i[1] if i else re.sub(r'[^a-z0-9]+', '-', tx.lower().translate(str.maketrans('áéíóúüñ', 'aeiouun'))).strip('-')[:50]
        while k in u: k += '-2'
        u.add(k); L.append((k, tx)); return f'<h2 id="{k}">{m[2]}</h2>'
    return re.sub(r'<h2([^>]*)>(.*?)</h2>', r, t, flags=re.S), L
def indice(L, mas=''):
    if len(L) < 3: return f'<aside class="lado" aria-label="Índice y contacto">{mas}</aside>'
    return '<aside class="lado" aria-label="Índice y contacto"><details class="ind" open><summary>En esta página</summary><ol>' + ''.join(f'<li><a href="#{k}">{t}</a></li>' for k, t in L) + f'</ol></details>{mas}</aside>'
def faq(b):
    """Líneas '? pregunta' seguidas de '= respuesta' -> acordeón."""
    Q = re.findall(r'^\? (.+)\n= (.+)$', b, flags=re.M)
    if not Q: return b, [], None
    h = '<h2>Preguntas frecuentes</h2><div class="faq">' + ''.join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in Q) + '</div>'
    b = re.sub(r'(?:^\? .+\n= .+\n?)+', lambda m: h, b, count=1, flags=re.M)
    return b, Q, {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': plano(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plano(a)}} for q, a in Q]}
def foto(n, alt, carpeta='servicios', w=1200, h=1000, s=720, lazy=False, tam='(max-width:900px) 100vw, 45vw'):
    return f'<img src="img/{carpeta}/{n}.webp" srcset="img/{carpeta}/{n}-{s}.webp {s}w, img/{carpeta}/{n}.webp {w}w" sizes="{tam}" width="{w}" height="{h}" alt="{e(alt)}"' + (' loading="lazy" decoding="async">' if lazy else ' fetchpriority="high">')
def tarjeta(a, lazy=True, nivel='h2'):
    return f'''<article class="post" data-cat="{a['categoria']}" data-t="{e(plano(a['titulo'] + ' ' + a['resumen']).lower())}"><a href="{a['slug']}.html"><span class="im"><img src="img/articulos/{a['imagen']}-600.webp" width="600" height="375" alt=""{' loading="lazy" decoding="async"' if lazy else ''}></span><p class="post-c">{CATS[a['categoria']]}{f' <time datetime="{a["fecha"]}">{fechal(a["fecha"])}</time>' if a['fecha'] else ''}</p><{nivel}>{a['titulo']}</{nivel}></a></article>'''

def main():
    global META
    arts = [leer(f) for f in glob.glob(AQUI + '/articulos/*.html')]
    for m, _ in arts: m['fecha'] = m.get('fecha', '').strip().strip('-')
    arts.sort(key=lambda x: x[0]['fecha'] or '2000', reverse=True); A = [m for m, _ in arts]
    FAQS = {}
    # ----- Servicios y páginas -----
    for f in sorted(glob.glob(AQUI + '/paginas/*.html')):
        m, b = leer(f); META = {}; USADAS.clear(); JUSADA.clear(); s = m['slug']; tipo = m.get('tipo', 'servicio')
        b = macros(b)
        b = b.replace('<!--ultimas-->', '<div class="posts">' + ''.join(tarjeta(a, nivel='h3') for a in [x for x in A if x['categoria'] != 'english'][:3]) + '</div>')
        b = b.replace('<!--formulario-->', formulario()).replace('<!--formulario-en-->', formulario('Consulta en inglés', en=True))
        if tipo == 'libre':
            b, Q, g = faq(b)
            if s == 'preguntas-frecuentes': PF = (m, b); continue
            g2 = [g] if g else []
            pagina(s, m['seo'], m['descripcion'], b, act=s, grafo=g2, noindex=m.get('noindex') == 'si', lang=m.get('lang', 'es'), clase=m.get('clase', '')); continue
        if tipo == 'legal':
            v, mg = migas([('index', 'Inicio'), ('', m['titulo'])])
            pagina(s, m['seo'], m['descripcion'], f'<div class="env legal">{v}<h1>{m["titulo"]}</h1>{b}</div>', grafo=[mg]); continue
        # servicio
        penal = m.get('area') == 'penal'; b, Q, g = faq(b); FAQS[s] = (m, Q)
        intro, _, resto = b.partition('<!--cuerpo-->')
        resto, L = anclas(resto); fu = fuentes(); intro = intro.replace('<aside class="ya">', '<aside class="ya" aria-label="Qué hacer ahora">')
        ruta = [('index', 'Inicio')] + ([('derecho-penal', 'Derecho penal')] if penal and s != 'derecho-penal' else [] if penal else [('servicios', 'Servicios')]) + [('', m['miga'])]
        v, mg = migas(ruta)
        rel = [a for a in A if a['slug'] in m.get('articulos', '').split()]
        rh = f'<section class="env rel"><h2>Para profundizar</h2><div class="posts">{"".join(tarjeta(a, nivel="h3") for a in rel[:3])}</div></section>' if rel else ''
        lado = f'<div class="lado-c"><p>¿Es tu caso?</p><a class="btn" href="tel:{TEL}">{ICO["tel"]}{TELV}</a><a href="{WA}" rel="noopener">Escribir por WhatsApp</a></div>'
        cta = f'<p class="hero-b"><a class="btn" href="tel:{TEL}">{ICO["tel"]}Llamar</a><a class="btn sec" href="{WA}" rel="noopener">{ICO["wa"]}WhatsApp</a></p>'
        vis = f'<div class="hero-v">{foto(m["foto"], m["alt"])}</div>' if m.get('foto') else ''
        svc = {'@type': 'Service', 'name': m['titulo'], 'description': m['descripcion'], 'provider': {'@id': URL + '#despacho'}, 'areaServed': NEGOCIO['areaServed'], 'url': f'{URL}{s}.html'}
        cuerpo = f'''<section class="hero-s{' penal' if penal else ''}"><div class="env hero-s-in"><div class="hero-t">{v}<h1>{m["titulo"]}</h1><p class="lead">{m["lead"]}</p>{cta}</div>{vis}{"" if penal else intro}</div></section>{f'<div class="env ya-w">{intro}</div>' if penal else ""}
<div class="env dosc">{indice(L, lado)}<div class="texto">{resto}{fu}</div></div>{rh}{formulario("Consulta: " + m["miga"], "Penal" if penal else AREAF.get(s, ""))}'''
        pagina(s, m['seo'], m['descripcion'], cuerpo, act=s, grafo=[mg, svc] + ([g] if g else []), clase=f'p-penal s-{s}' if penal else '', og=f'img/servicios/{m["foto"]}.webp' if m.get('foto') else 'img/og.jpg')
    # ----- Preguntas frecuentes (se alimentan de cada servicio) -----
    m, b = PF; sec = ''
    for s in ['derechoFamilia', 'desahucios', 'gastos-hipoteca', 'regularizacion-de-fincas', 'reclamacion-de-deudas', 'gestion-de-deudas'] + [p[0] for p in PENAL[1:]]:
        if s not in FAQS or not FAQS[s][1]: continue
        mm, Q = FAQS[s]; sec += f'<h2>{mm["miga"]}</h2><div class="faq">' + ''.join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in Q) + f'</div><p><a href="{s}.html">Más sobre {mm["miga"][0].lower() + mm["miga"][1:]}</a></p>'
    sec, L = anclas(sec); v, mg = migas([('index', 'Inicio'), ('', 'Preguntas frecuentes')])
    pagina('preguntas-frecuentes', m['seo'], m['descripcion'], f'<section class="cab-p"><div class="env">{v}<h1>{m["titulo"]}</h1>{b}</div></section><div class="env dosc">{indice(L)}<div class="texto">{sec}</div></div>{formulario()}', grafo=[mg])
    # ----- Artículos -----
    for m, b in arts:
        META = {'fecha': m['fecha']}; USADAS.clear(); JUSADA.clear(); en = m['categoria'] == 'english'
        b, L = anclas(macros(b)); mins = max(2, round(len(plano(b).split()) / 220))
        v, mg = migas([('index', 'Inicio'), ('blog', 'Blog'), ('', CATS[m['categoria']])])
        rel = [a for a in A if a['categoria'] == m['categoria'] and a is not m][:3]
        rel += [a for a in A if a not in rel and a is not m and a['categoria'] != 'english'][:3 - len(rel)]
        sv, sn = SERV[m['categoria']]
        Q = re.findall(r'<details>\s*<summary>(.*?)</summary>\s*<div>(.*?)</div>\s*</details>', b, flags=re.S)
        g = {'@type': 'BlogPosting', 'headline': m['titulo'][:110], 'description': corta(m['descripcion']), 'image': f"{URL}img/articulos/{m['imagen']}.webp", 'author': {'@id': URL + '#antonio'}, 'publisher': {'@id': URL + '#despacho'}, 'mainEntityOfPage': f"{URL}{m['slug']}.html", 'inLanguage': 'en' if en else 'es', **({'datePublished': m['fecha']} if m['fecha'] else {})}
        gf = [{'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': plano(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plano(a)}} for q, a in Q]}] if Q else []
        fe = f'<time datetime="{m["fecha"]}">{fechal(m["fecha"])}</time>, ' if m['fecha'] else ''
        firma = f'{"By" if en else "Por"} <a href="nosotros.html">Antonio Javier Gaitán Peña</a>. {fe}{mins} min {"read" if en else "de lectura"}'
        lado = f'<div class="lado-c"><p>{"Is this your case?" if en else "¿Es tu caso?"}</p><a class="btn" href="tel:{TEL}">{ICO["tel"]}{TELV}</a><a href="{sv}.html">{sn}</a></div>'
        cuerpo = f'''<article><header class="cab-a"><div class="env cab-a-in"><div>{v}<h1>{m["titulo"]}</h1><p class="firma">{firma}</p></div><img src="img/articulos/{m["imagen"]}.webp" srcset="img/articulos/{m["imagen"]}-600.webp 600w, img/articulos/{m["imagen"]}.webp 1200w" sizes="(max-width:900px) 100vw, 40vw" width="1200" height="750" alt="" fetchpriority="high"></div></header>
<div class="env dosc">{indice(L, lado)}<div class="texto">{b}</div></div></article>
<section class="env rel"><h2>{"More articles" if en else "Sigue leyendo"}</h2><div class="posts">{"".join(tarjeta(a, nivel="h3") for a in rel)}</div></section>{formulario("Consulta desde el blog: " + m["titulo"][:60], AREAF.get(m["categoria"], ""), en)}'''
        t = m['seo'] if len(m['seo']) > 46 else m['seo'] + ' | Antonio Gaitán'
        pagina(m['slug'], t, m['descripcion'], cuerpo, act='blog', grafo=[mg, g] + gf, og=f"img/articulos/{m['imagen']}.webp", lang='en' if en else 'es', tipo='article')
    # ----- Blog -----
    META = {}; cu = {k: sum(a['categoria'] == k for a in A) for k in CATS}
    bot = f'<button type="button" class="on" data-f="" aria-pressed="true">Todo <span>{len(A)}</span></button>' + ''.join(f'<button type="button" data-f="{k}" aria-pressed="false">{n} <span>{cu[k]}</span></button>' for k, n in CATS.items() if cu[k])
    v, mg = migas([('index', 'Inicio'), ('', 'Blog')])
    lst = {'@type': 'Blog', 'name': 'Blog jurídico de Antonio Gaitán Abogados', 'url': URL + 'blog.html', 'blogPost': [{'@type': 'BlogPosting', 'headline': a['titulo'][:110], 'url': f"{URL}{a['slug']}.html"} for a in A]}
    pagina('blog', 'Blog jurídico: familia, vivienda, deudas y penal | Antonio Gaitán Abogados', 'Guías claras con sentencias y artículos enlazados: divorcio, custodia, desahucios, deudas, herencias y penal. Escritas por un abogado en Adra (Almería).',
      f'''<section class="cab-p"><div class="env">{v}<h1>El blog</h1><p class="lead">Guías breves con la ley y las sentencias enlazadas, para que puedas comprobarlo todo. Si buscas respuesta a tu caso, <a href="#consulta">cuéntanoslo</a>.</p>
<div class="filtro"><label class="busca"><span class="vh">Buscar en el blog</span><input type="search" id="busca" placeholder="Busca: custodia, desahucio, alcoholemia…"></label><div class="chips" role="group" aria-label="Filtrar por tema">{bot}</div></div></div></section>
<div class="env"><div class="posts todos" id="lista">{"".join(tarjeta(a, i > 2) for i, a in enumerate(A))}</div><p class="vacio" id="vacio" hidden>Nada con esas palabras. Prueba otra búsqueda o <a href="#consulta">pregúntanos directamente</a>.</p></div>{formulario("Consulta desde el blog")}''', act='blog', grafo=[mg, lst])
    # ----- Redirecciones -----
    for de, a in {'gastoshipoteca': 'desahucios', 'accidentesTrafico': 'servicios', 'leySegundaOportunidad': 'gestion-de-deudas', 'pension-compensatoria-divorcio-almería': 'pension-compensatoria-divorcio-almeria', 'politicaDePrivacidad': 'politicaprotecciondatos'}.items():
        open(os.path.join(RAIZ, de + '.html'), 'w', encoding='utf8').write(f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>Página trasladada</title><link rel="canonical" href="{URL}{a}.html"><meta http-equiv="refresh" content="0;url={a}.html"><p>Esta página está ahora en <a href="{a}.html">{a}.html</a>.</p></html>')
    # ----- Sitemap y RSS -----
    open(os.path.join(RAIZ, 'sitemap.xml'), 'w', encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc><lastmod>{f}</lastmod></url>\n' for u, f in MAPA) + '</urlset>\n')
    open(os.path.join(RAIZ, 'rss.xml'), 'w', encoding='utf8').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Antonio Gaitán Abogados</title><link>{URL}blog.html</link><description>Blog jurídico</description><language>es</language>' + ''.join(f"<item><title>{e(a['titulo'])}</title><link>{URL}{a['slug']}.html</link><guid>{URL}{a['slug']}.html</guid><description>{e(a['resumen'])}</description>" + (f"<pubDate>{datetime.datetime.fromisoformat(a['fecha']).strftime('%a, %d %b %Y 09:00:00 +0100')}</pubDate>" if a['fecha'] else '') + '</item>' for a in A[:20]) + '</channel></rss>\n')
    open(os.path.join(RAIZ, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n')
    print(f'{len(MAPA)} páginas indexables, {len(A)} artículos.')
if __name__ == '__main__': main()
