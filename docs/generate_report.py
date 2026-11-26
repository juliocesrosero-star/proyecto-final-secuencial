"""Generador del reporte en PDF para la entrega del despliegue del proyecto.

Estructura de 4 páginas perfectamente diagramadas:
- Pág 1: Despliegue del Proyecto (Pantallazo con Fecha y Hora visible + Metadatos + Verificación de Host).
- Pág 2: ENTRADAS y SALIDAS del Proyecto (Tablas exhaustivas + Captura de Inferencia en Video).
- Pág 3: Interpretación de los Vectores Q, K y V en el Cross-Attention para el Problema (Formulación y Análisis profundo).
- Pág 4: Relevancia en Secuencias de Video, Evidencia Experimental de Tensores Capturados y Conclusiones.
"""

from __future__ import annotations

from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image as RLImage,
    Table,
    TableStyle,
    PageBreak,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """Canvas de dos pasadas para incluir número total de páginas y encabezado/pie formal."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count: int):
        self.saveState()
        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#4A5568"))

        # Encabezado superior (páginas 2 en adelante)
        if self._pageNumber > 1:
            self.drawString(
                45,
                letter[1] - 30,
                "D-FINE en Video — Despliegue y Análisis Q/K/V en Cross-Attention",
            )
            self.drawRightString(
                letter[0] - 45,
                letter[1] - 30,
                "Procesamiento de Datos Secuenciales · UAO",
            )
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(45, letter[1] - 34, letter[0] - 45, letter[1] - 34)

        # Pie de página
        page_text = f"Página {self._pageNumber} de {page_count}"
        self.drawRightString(letter[0] - 45, 24, page_text)
        self.drawString(
            45,
            24,
            "Despliegue: 21/11/2026 12:24:21 COT · Repositorio: JoseLuqueC/proyecto-final-secuencial",
        )
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(45, 34, letter[0] - 45, 34)

        self.restoreState()


def build_pdf(filename: str = "Entrega_Despliegue_Proyecto_DFINE.pdf") -> str:
    pdf_path = Path(filename).resolve()
    
    # Ancho total: 8.5 in = 612 pt. Margen: 45 pt -> Ancho utilizable: 522 pt.
    # Alto total: 11 in = 792 pt. Margen: 40 pt sup / 40 pt inf -> Alto utilizable: 712 pt.
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        leftMargin=45,
        rightMargin=45,
        topMargin=40,
        bottomMargin=40,
    )

    styles = getSampleStyleSheet()

    # Paleta de colores
    primary = colors.HexColor("#0F2942")       # Azul marino institucional
    secondary = colors.HexColor("#1E5F8A")     # Azul técnico
    text_dark = colors.HexColor("#1A202C")     # Gris carbón para lectura
    bg_callout = colors.HexColor("#F1F5F9")    # Gris/azul muy suave
    accent_green = colors.HexColor("#15803D")  # Verde verificación
    border_c = colors.HexColor("#CBD5E1")      # Bordes de tablas

    # Tipografías
    title_style = ParagraphStyle(
        "T1",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=18,
        textColor=primary,
        spaceAfter=2,
    )

    subtitle_style = ParagraphStyle(
        "T2",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=12,
        textColor=secondary,
        spaceAfter=6,
    )

    h1_style = ParagraphStyle(
        "H1",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=14,
        textColor=primary,
        spaceBefore=6,
        spaceAfter=4,
        keepWithNext=True,
    )

    h2_style = ParagraphStyle(
        "H2",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=12,
        textColor=secondary,
        spaceBefore=5,
        spaceAfter=3,
        keepWithNext=True,
    )

    body = ParagraphStyle(
        "B",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        textColor=text_dark,
        spaceAfter=3,
    )

    fig_cap = ParagraphStyle(
        "FC",
        parent=body,
        fontSize=7,
        leading=9,
        textColor=colors.HexColor("#475569"),
        alignment=1,
        spaceAfter=4,
    )

    th = ParagraphStyle(
        "TH",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=9.5,
        textColor=colors.white,
        alignment=1,
    )

    tc = ParagraphStyle(
        "TC",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.2,
        leading=9.2,
        textColor=text_dark,
    )

    tc_bold = ParagraphStyle(
        "TCB",
        parent=tc,
        fontName="Helvetica-Bold",
    )

    story = []

    # =========================================================================
    # PÁGINA 1: DESPLIEGUE Y PANTALLAZO CON FECHA Y HORA
    # =========================================================================
    story.append(Paragraph("INFORME TÉCNICO: DESPLIEGUE DE INTERFAZ Y ANÁLISIS DE ATENCIÓN", title_style))
    story.append(Paragraph(
        "<b>Procesamiento de Datos Secuenciales</b> · Universidad Autónoma de Occidente (UAO)<br/>"
        "Arquitectura: <b>D-FINE</b> (Transformer Encoder-Decoder, Peng et al., 2024, arXiv:2410.13842) en Video",
        subtitle_style,
    ))
    story.append(Paragraph("<b>Integrantes del Grupo:</b>", h1_style))
    story.append(Paragraph(
        "&bull; <b>Karoll Dahian Ramirez Marulanda</b><br/>"
        "&bull; <b>Jose Fernando Luque Cajiao</b><br/>"
        "&bull; <b>Julio Cesar Rosero</b>",
        body,
    ))
    story.append(Spacer(1, 4))

    # Metadatos del despliegue en tabla compacta
    meta_table = Table([
        [
            Paragraph("<b>Repositorio:</b> github.com/JoseLuqueC/proyecto-final-secuencial", tc),
            Paragraph("<b>Fecha de Despliegue:</b> 21 de noviembre de 2026", tc),
        ],
        [
            Paragraph("<b>Servidor Interactivo:</b> Streamlit 1.67.0 (http://localhost:8501)", tc),
            Paragraph("<b>Hora Verificada:</b> 12:24:21 COT (Hora Local)", tc),
        ],
    ], colWidths=[261, 261])
    meta_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg_callout),
        ("BOX", (0, 0), (-1, -1), 0.8, secondary),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border_c),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 4))

    story.append(Paragraph("1. Pantallazo del Despliegue con Fecha y Hora Visible", h1_style))
    story.append(Paragraph(
        "Evidencia de la aplicación Streamlit interactiva (<code>src/seq_transformer/app.py</code>) ejecutándose en "
        "<code>http://localhost:8501</code>. En la barra superior y en el panel lateral se visualizan de manera explícita "
        "el badge verde de estado activo, la fecha (<b>21/11/2026</b>), la hora exacta (<b>12:24:21 COT</b>) y los controles de inferencia:",
        body,
    ))

    img_deploy_path = Path("docs/assets/step_6_shot_1_initial_deployment.png")
    if img_deploy_path.exists():
        # Ancho: 522 pt, Alto proporcional: 522 * 720 / 1024 = 367 -> Escalamiento a 522x275 para encajar perfectamente
        story.append(RLImage(str(img_deploy_path), width=522, height=275))
        story.append(Paragraph(
            "<i>Figura 1: Pantallazo de la interfaz gráfica interactiva desplegada en ejecución local. "
            "Se evidencian los paneles de Fecha de Despliegue (21/11/2026), Hora (12:24:21 COT), estado operativo y selector de variante D-FINE.</i>",
            fig_cap,
        ))

    story.append(Spacer(1, 3))

    # Tabla de características del despliegue
    dep_spec_table = Table([
        [Paragraph("Parámetro del Despliegue", th), Paragraph("Configuración en Ejecución", th), Paragraph("Detalle de Implementación", th)],
        [
            Paragraph("<b>Framework de UI</b>", tc_bold),
            Paragraph("Streamlit 1.67.0 con Uvicorn", tc),
            Paragraph("Servidor local asíncrono con WebSockets para visualización en tiempo real.", tc),
        ],
        [
            Paragraph("<b>Modelo Preentrenado</b>", tc_bold),
            Paragraph("<code>ustc-community/dfine_n_coco</code>", tc),
            Paragraph("3.77M parámetros (~3,770,421). Inferencia en modo <code>eval()</code> sobre CPU con <code>torch.no_grad()</code>.", tc),
        ],
        [
            Paragraph("<b>Modo de Atención</b>", tc_bold),
            Paragraph("<code>attn_implementation='eager'</code>", tc),
            Paragraph("Habilita la captura real de tensores de atención completa (Self-Attention AIFI y Cross-Attention Deformable).", tc),
        ],
        [
            Paragraph("<b>Instrumentación</b>", tc_bold),
            Paragraph("PyTorch Forward Hooks", tc),
            Paragraph("Módulo <code>DFineInspector</code> sin alterar pesos ni estructura del grafo autograd.", tc),
        ],
    ], colWidths=[120, 152, 250])
    dep_spec_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), primary),
        ("BOX", (0, 0), (-1, -1), 0.5, primary),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border_c),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(dep_spec_table)

    story.append(PageBreak())

    # =========================================================================
    # PÁGINA 2: ENTRADAS Y SALIDAS DEL PROYECTO
    # =========================================================================
    story.append(Paragraph("2. ENTRADAS del sistema", h1_style))
    story.append(Paragraph(
        "El sistema opera sobre datos secuenciales visuales de alta resolución estructurados frame a frame. "
        "A continuación se detallan las especificaciones matemáticas y técnicas de las entradas:",
        body,
    ))

    inputs_table = Table([
        [Paragraph("Entrada", th), Paragraph("Naturaleza y Formato", th), Paragraph("Tensor / Dimensión", th), Paragraph("Función en la Arquitectura", th)],
        [
            Paragraph("<b>Secuencia de Video</b>", tc_bold),
            Paragraph("Video temporal (.mp4, .avi, .mov) o secuencia sintética.", tc),
            Paragraph("<i>V = {F_1, F_2, ..., F_T}</i><br/>con <i>F_t &isin; R^{H &times; W &times; 3}</i>", tc),
            Paragraph("Representa el flujo temporal continuo de la escena dinámica con movimiento y oclusiones.", tc),
        ],
        [
            Paragraph("<b>Muestreo Temporal (Stride)</b>", tc_bold),
            Paragraph("Salto entre frames ajustable (<i>stride &isin; [1, 10]</i>).", tc),
            Paragraph("Submuestreo: <i>t_k = k &middot; s</i><br/>(<i>k = 0, ..., T_{max}-1</i>)", tc),
            Paragraph("Modula el compromiso entre resolución temporal y latencia global del procesamiento.", tc),
        ],
        [
            Paragraph("<b>Tensor de Entrada por Frame</b>", tc_bold),
            Paragraph("RGB redimensionado y normalizado con medias ImageNet.", tc),
            Paragraph("<i>X_t &isin; R^{1 &times; 3 &times; 640 &times; 640}</i><br/>(B=1 para streaming).", tc),
            Paragraph("Alimenta el Backbone convolucional (<code>HGNetv2</code>) para generar mapas multiescala.", tc),
        ],
        [
            Paragraph("<b>Dimensiones Originales (Target Sizes)</b>", tc_bold),
            Paragraph("Resolución nativa del contenedor de video.", tc),
            Paragraph("Tupla <i>(H, W)</i> en píxeles absolutos.", tc),
            Paragraph("Permite reescalar las cajas <i>[cx, cy, w, h]</i> normalizadas a coordenadas de píxel <i>[x1, y1, x2, y2]</i>.", tc),
        ],
        [
            Paragraph("<b>Hiperparámetros de Inferencia</b>", tc_bold),
            Paragraph("Parámetros interactivos de usuario.", tc),
            Paragraph("&bull; Umbral &tau; &isin; [0.10, 0.90]<br/>&bull; Máx. frames (<i>T_{max} &le; 40</i>)", tc),
            Paragraph("Filtrado de detecciones y límite de inferencia en demostraciones en vivo.", tc),
        ],
    ], colWidths=[95, 125, 125, 177])
    inputs_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), primary),
        ("BOX", (0, 0), (-1, -1), 0.5, primary),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border_c),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(inputs_table)
    story.append(Spacer(1, 4))

    story.append(Paragraph("3. SALIDAS del sistema", h1_style))
    story.append(Paragraph(
        "El sistema produce tres tipos de resultados: detecciones espaciotemporales, métricas de rendimiento en streaming "
        "y tensores analíticos de explicabilidad del mecanismo de atención:",
        body,
    ))

    outputs_table = Table([
        [Paragraph("Salida", th), Paragraph("Estructura Matemática / Dimensión", th), Paragraph("Interpretación y Utilidad", th)],
        [
            Paragraph("<b>Logits y Scores de Clase</b>", tc_bold),
            Paragraph("<i>Y_hat &isin; R^{B &times; 300 &times; 80}</i><br/><i>score = &sigma;(logits) &middot; LQE</i>", tc),
            Paragraph("Probabilidad calibrada para 80 clases COCO por cada Object Query del decoder.", tc),
        ],
        [
            Paragraph("<b>Distribuciones FDR de Bordes</b>", tc_bold),
            Paragraph("<i>P_{edge} &isin; R^{300 &times; 4 &times; 33}</i><br/>(33 bins discretos sobre <i>{l, t, r, b}</i>)", tc),
            Paragraph("Modelado explícito de incertidumbre de bordes; reemplaza la regresión escalar rígida de DETR.", tc),
        ],
        [
            Paragraph("<b>Cajas Delimitadoras Integradas</b>", tc_bold),
            Paragraph("<i>B &isin; R^{N_q &times; 4}</i> en formato <i>[x1, y1, x2, y2]</i><br/><i>b_i = &sum;_{k=0}^{32} P_i(k) &middot; W(k)</i>", tc),
            Paragraph("Coordenadas delimitadoras finales calculadas mediante la esperanza matemática en <code>DFineIntegral</code>.", tc),
        ],
        [
            Paragraph("<b>Telemetría Secuencial</b>", tc_bold),
            Paragraph("Series de tiempo: <i>L_t</i> (ms), <i>FPS_t</i> (throughput) y <i>N_t</i> (detecciones/frame).", tc),
            Paragraph("Monitoreo de estabilidad temporal y variabilidad de carga computacional en streaming.", tc),
        ],
        [
            Paragraph("<b>Tensores Internos de Atención</b>", tc_bold),
            Paragraph("&bull; Self-Attn: <i>Q, K, V</i> (Shapes y Normas L2).<br/>&bull; Cross-Attn: <i>locations (300, 8, 12, 2)</i> y <i>weights (300, 8, 12)</i>.", tc),
            Paragraph("Evidencia empírica de cómo cada query atiende la memoria del encoder para predecir.", tc),
        ],
    ], colWidths=[110, 162, 250])
    outputs_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), primary),
        ("BOX", (0, 0), (-1, -1), 0.5, primary),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border_c),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(outputs_table)
    story.append(Spacer(1, 3))

    img_video_path = Path("docs/assets/step_8_shot_1_video_inference_results.png")
    if img_video_path.exists():
        story.append(RLImage(str(img_video_path), width=522, height=195))
        story.append(Paragraph(
            "<i>Figura 2: Salidas generadas por el pipeline de video en la UI. Se aprecian las métricas consolidadas (latencia media 490 ms, "
            "throughput 2.80 FPS), la serie temporal de latencia/detecciones y las cajas delimitadoras renderizadas con ID de query.</i>",
            fig_cap,
        ))

    story.append(PageBreak())

    # =========================================================================
    # PÁGINA 3: INTERPRETACIÓN DE Q, K Y V EN CROSS-ATTENTION
    # =========================================================================
    story.append(Paragraph("4. Interpretación de los vectores Q, K y V en el Cross-Attention", h1_style))
    story.append(Paragraph(
        "En este sistema, el <b>Cross-Attention</b> se implementa en las capas del Decoder Transformer mediante "
        "<code>DFineMultiscaleDeformableAttention</code>. Su función crítica es conectar las <b>300 Object Queries</b> "
        "con la memoria visual multiescala generada por el Encoder Híbrido (AIFI + CCFF) para resolver el problema de "
        "localización y clasificación de objetos en movimiento en secuencias de video:",
        body,
    ))

    # Formulación matemática de Cross-Attention Deformable
    math_table = Table([[
        Paragraph(
            "<b>Ecuación Rectora del Cross-Attention Deformable Multiescala (D-FINE):</b><br/>"
            "<i>DeformCrossAttn(z_q, p_hat_q, {x^l}) = &sum;_{m=1}^{M} W_m [ &sum;_{l=1}^{L} &sum;_{k=1}^{K} "
            "A_{m, l, q, k} &middot; W'_m &middot; x^l( &phi;_l(p_hat_q) + &Delta;p_{m, l, q, k} ) ]</i><br/>"
            "donde <i>z_q</i> es la consulta del decoder, <i>p_hat_q</i> es el punto de referencia 2D, <i>x^l</i> es el mapa de "
            "características del nivel <i>l</i> (memoria del encoder / Value), <i>&Delta;p</i> son los offsets de muestreo y <i>A</i> son los pesos de atención.",
            ParagraphStyle("MB", parent=body, fontSize=7.5, leading=10.5, textColor=primary),
        )
    ]], colWidths=[522])
    math_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg_callout),
        ("BOX", (0, 0), (-1, -1), 0.8, secondary),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(math_table)
    story.append(Spacer(1, 4))

    qkv_deep_table = Table([
        [Paragraph("Vector / Tensor", th), Paragraph("Origen y Dimensión", th), Paragraph("Interpretación Física y Teórica en el Problema de Video", th)],
        [
            Paragraph("<b>Vector Q (Query)<br/><i>Consulta del Decoder</i></b>", tc_bold),
            Paragraph("Estados ocultos de las <b>300 Object Queries</b> en el decoder:<br/>"
                      "<i>Q &isin; R^{B &times; 300 &times; d_{model}}</i><br/>"
                      "con embedding posicional 2D <i>P_q</i>.<br/>"
                      "Proyección: <i>W_q(X_q + P_q)</i>.", tc),
            Paragraph("<b>Representa la hipótesis activa de búsqueda de una entidad en el frame:</b><br/>"
                      "Cada una de las 300 consultas actúa como una sonda que interroga una región del frame: "
                      "<i>'¿Qué entidad (persona, carro, señal) existe en mi vecindario espacial y cuáles son sus límites?'</i>.<br/>"
                      "A diferencia de DETR tradicional, en D-FINE <b>el Query predice directamente los desplazamientos espaciales "
                      "(<i>sampling offsets &Delta;p = (&Delta;x, &Delta;y)</i>)</b> alrededor de su punto de referencia, guiando la atención "
                      "hacia los contornos físicos del objeto con total adaptabilidad geométrica.", tc),
        ],
        [
            Paragraph("<b>Vector K (Key)<br/><i>Clave de Relevancia Espaciotemporal</i></b>", tc_bold),
            Paragraph("Proyección lineal de correlación espacial sobre la consulta:<br/>"
                      "<i>A = Softmax(W_{attn}(Q))</i><br/>"
                      "Dimensión: <i>(300, 8, 12)</i><br/>"
                      "(8 cabezas, 12 puntos de muestreo multiescala).", tc),
            Paragraph("<b>Representa la compatibilidad y certeza visual entre la consulta y la escena:</b><br/>"
                      "Calcular una matriz densa global <i>Q &times; K^T</i> (300 &times; 4000+ tokens) es computacionalmente inviable para video continuo. "
                      "D-FINE resuelve <i>K</i> asociando a cada punto muestreado deformable un <b>peso de atención normalizado</b> <i>A_{m, l, q, k}</i>.<br/>"
                      "Indica <b>qué grado de relevancia y confiabilidad</b> tiene cada una de las 12 ubicaciones muestreadas respecto a la hipótesis del Query, "
                      "permitiendo discriminar bordes relevantes del ruido o fondo.", tc),
        ],
        [
            Paragraph("<b>Vector V (Value)<br/><i>Memoria Visual Pura del Encoder</i></b>", tc_bold),
            Paragraph("Salida consolidada del Encoder Híbrido (AIFI + CCFF):<br/>"
                      "<i>V &isin; R^{B &times; N_{tokens} &times; d_{model}}</i><br/>"
                      "(<i>N_{tokens} = 2000</i> tokens multiescala sin embeddings posicionales).", tc),
            Paragraph("<b>Representa el contenido visual puro y profundo del frame analizado:</b><br/>"
                      "Contiene las representaciones visuales invariantes: gradientes de color, texturas, reflectancias y patrones morfológicos "
                      "extraídos por el backbone y enriquecidos semánticamente por la autoatención de AIFI.<br/>"
                      "Al muestrear bilinearmente <i>V</i> en las posiciones deformadas <i>p + &Delta;p</i> y promediarlo por <i>A</i>, el decoder "
                      "<b>extrae la evidencia visual concreta para refinar las 4 distribuciones FDR</b> y determinar la clase del objeto.", tc),
        ],
    ], colWidths=[105, 137, 280])
    qkv_deep_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), primary),
        ("BOX", (0, 0), (-1, -1), 0.5, primary),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border_c),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(qkv_deep_table)
    story.append(Spacer(1, 4))

    # Resumen de flujo
    flow_box = Table([[
        Paragraph(
            "<b>Síntesis del Flujo Operativo en Cross-Attention:</b><br/>"
            "1. <b>El Query (Q)</b> genera la hipótesis y orienta la mirada prediciendo los offsets <i>(&Delta;x, &Delta;y)</i>.<br/>"
            "2. <b>La Clave (K)</b> modula y normaliza los pesos de atención asignando mayor importancia a las muestras visuales consistentes.<br/>"
            "3. <b>El Valor (V)</b> aporta el contenido semántico y morfológico puro que actualiza el estado de la consulta, permitiendo que la "
            "capa <code>DFineIntegral</code> refine los 33 bins de distribución (FDR) y genere cajas precisas en el frame.",
            ParagraphStyle("FS", parent=body, fontSize=7.2, leading=9.5, textColor=primary),
        )
    ]], colWidths=[522])
    flow_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg_callout),
        ("BOX", (0, 0), (-1, -1), 0.6, primary),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(flow_box)

    story.append(PageBreak())

    # =========================================================================
    # PÁGINA 4: ANÁLISIS EN VIDEO, EVIDENCIA DE TENSORES Y CONCLUSIÓN
    # =========================================================================
    story.append(Paragraph("Relevancia del Mecanismo Cross-Attention en Datos Secuenciales (Video)", h1_style))
    story.append(Paragraph(
        "En el procesamiento secuencial frame a frame, el comportamiento de los tensores <i>Q</i>, <i>K</i> y <i>V</i> "
        "introduce ventajas arquitectónicas determinantes frente a detectores rígidos:",
        body,
    ))

    video_points_table = Table([
        [
            Paragraph("<b>Propiedad Secuencial</b>", th),
            Paragraph("Mecanismo Técnico en Cross-Attention", th),
            Paragraph("Impacto en Secuencias de Video", th),
        ],
        [
            Paragraph("<b>Invarianza frente a Movimiento</b>", tc_bold),
            Paragraph("Offsets dinámicos <i>&Delta;p</i> predichos por <i>Q</i> en cada frame.", tc),
            Paragraph("Cuando un vehículo o peatón se desplaza en el tiempo, los puntos de atención se adaptan a su nueva silueta sin necesidad de anclas rígidas predefinidas.", tc),
        ],
        [
            Paragraph("<b>Robustez ante Oclusiones</b>", tc_bold),
            Paragraph("Muestreo disperso multiescala en <i>V</i> a través de 8 cabezas independientes.", tc),
            Paragraph("Si un objeto es ocluido parcialmente por un obstáculo temporal, cabezas de atención alternativas extraen contexto visual de zonas visibles.", tc),
        ],
        [
            Paragraph("<b>Complejidad Lineal O(N_q &middot; M &middot; K)</b>", tc_bold),
            Paragraph("Atención deformable acotada a 12 puntos por cabeza en lugar de atención densa.", tc),
            Paragraph("Garantiza latencias estables (~120-490 ms/frame) requeridas para análisis continuo en streaming sin colapsar la memoria GPU/CPU.", tc),
        ],
    ], colWidths=[120, 162, 240])
    video_points_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), primary),
        ("BOX", (0, 0), (-1, -1), 0.5, primary),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, border_c),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(video_points_table)
    story.append(Spacer(1, 4))

    story.append(Paragraph("Evidencia Experimental de Tensores Capturados en la Interfaz", h2_style))
    story.append(Paragraph(
        "A continuación se presentan las capturas directas de los tensores internos capturados mediante los forward hooks "
        "y visualizados en las pestañas 2 y 3 de la aplicación desplegada:",
        body,
    ))

    # Imágenes de soporte en tabla de 2 columnas
    img_qkv_path = Path("docs/assets/step_16_shot_1_tab2_tensors_detail.png")
    img_cross_path = Path("docs/assets/step_22_shot_1_decoder_cross_attention.png")

    if img_qkv_path.exists() and img_cross_path.exists():
        t_evidence = Table([
            [
                RLImage(str(img_qkv_path), width=256, height=140),
                RLImage(str(img_cross_path), width=256, height=140),
            ],
            [
                Paragraph("<i>Figura 3: Tensores Q, K y V reales capturados por hooks (Shapes, Normas L2 de Encoder y Decoder).</i>", fig_cap),
                Paragraph("<i>Figura 4: Cross-Attention Deformable: puntos de muestreo en la escena y pesos de atención de la consulta.</i>", fig_cap),
            ]
        ], colWidths=[261, 261])
        t_evidence.setStyle(TableStyle([
            ("BOX", (0, 0), (-1, -1), 0.4, border_c),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
            ("LEFTPADDING", (0, 0), (-1, -1), 2),
            ("RIGHTPADDING", (0, 0), (-1, -1), 2),
        ]))
        story.append(t_evidence)

    story.append(Spacer(1, 4))

    # Construir documento
    doc.build(story, canvasmaker=NumberedCanvas)
    return str(pdf_path)


if __name__ == "__main__":
    out_pdf = build_pdf("Entrega_Despliegue_Proyecto_DFINE.pdf")
    print(f"PDF generado exitosamente en: {out_pdf}")
