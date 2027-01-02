#!/usr/bin/env python3
"""CAD Lisp static store generator. Run: python3 build.py
Regenerates all HTML pages, sitemap.xml and robots.txt in this folder.
Edit PRODUCTS / ARTICLES below, then re-run. Downloads live in downloads/.
"""
import html, json, os, datetime

BASE = "https://cadlisps.netlify.app"
ADSENSE = "ca-pub-7511115833815306"
ROOT = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()

# ---------------- catalogue ----------------
# cat: lisp | blocks | plans ; tier: free | premium
PRODUCTS = [
 dict(slug="dimmaster", cat="lisp", tier="free", price=0, icon="dim",
  name="DimMaster — Dimension Control for AutoCAD Software",
  short="Select any part of a plan; DimMaster takes only its dimensions, then apply or create a dimension style, move or create a layer, scale for printing, set decimals, delete with confirmation, or select only.",
  ar="حدّد أي جزء من المخطط فيلتقط الأبعاد فقط، ثم طبّق أو أنشئ ستايل أبعاد وطبقة، وكبّر أو صغّر للطباعة، أو احذف بتأكيد.",
  file="downloads/Khaled-DimMaster.lsp", command="KDIM", version="1.0.0",
  features=["Only DIMENSION objects inside your selection are touched — walls, text and blocks are ignored",
            "Apply an existing dimension style, or create a new style copied faithfully from a base style",
            "Move dimensions to an existing layer or create a dedicated new layer with colour",
            "Overall print scale factor plus extra text and arrow factors, with 50%–200% presets",
            "Decimal precision control, delete with confirmation, select-only mode",
            "Locked-layer and annotative dimensions are skipped and reported; manual dimension text is never changed",
            "Whole operation is one UNDO group; the drawing is never saved automatically"],
  usage="Type APPLOAD, load Khaled-DimMaster.lsp, then type KDIM. Select the plan area (window, crossing, pre-selection, or type ALL), review the summary in the dialog, choose an action and press Execute. Add the file to Startup Suite in APPLOAD to load it with every drawing."),
 dict(slug="total-length", cat="lisp", tier="free", price=0, icon="ruler",
  name="TotalLength — Sum of Selected Lengths",
  short="Adds up the lengths of selected lines, polylines, arcs, circles, ellipses and splines and reports the total with a per-type breakdown. Read-only: nothing in the drawing changes.",
  ar="يجمع أطوال الخطوط والبوليلاين والأقواس المحددة ويعرض المجموع مع تفصيل حسب النوع، دون تعديل الرسم.",
  file="downloads/TotalLength.lsp", command="TLEN", version="1.0.0",
  features=["Works on LINE, LWPOLYLINE, POLYLINE, ARC, CIRCLE, ELLIPSE and SPLINE",
            "Reports total length in drawing units, object count and per-type breakdown",
            "Ideal for cable runs, pipe lengths, wall lengths and quantity checks",
            "Read-only and safe on any drawing"],
  usage="Load with APPLOAD, type TLEN, select the objects, press Enter. The total appears on the command line."),
 dict(slug="block-counter", cat="lisp", tier="free", price=0, icon="count",
  name="BlockCounter — Count Blocks by Name",
  short="Counts block references in your selection or the whole current space, grouped by block name and sorted by quantity. Dynamic blocks are counted by their effective name.",
  ar="يعدّ البلوكات في التحديد أو المخطط كاملاً مجمعة بالاسم ومرتبة حسب الكمية، مع دعم البلوكات الديناميكية.",
  file="downloads/BlockCounter.lsp", command="BCNT", version="1.0.0",
  features=["Selection mode or whole current space",
            "Dynamic blocks counted by effective name, not anonymous names",
            "Sorted report: most-used blocks first",
            "Read-only; perfect before schedules and quantity takeoff"],
  usage="Load with APPLOAD, type BCNT, choose All or Selection. Read the sorted count report on the command line (press F2 for the full list)."),
 dict(slug="layer-isolate", cat="lisp", tier="free", price=0, icon="layers",
  name="LayerIsolate — Isolate and Restore Layers",
  short="Isolate the layers of selected objects with one command, then restore every layer exactly as it was — on/off, freeze state and current layer included.",
  ar="يعزل طبقات العناصر المحددة بأمر واحد، ثم يعيد كل الطبقات لحالتها الأصلية تماماً بأمر ثانٍ.",
  file="downloads/LayerIsolate.lsp", command="LISO / LISOFF", version="1.0.0",
  features=["Remembers the exact state of every layer before isolating",
            "Other layers are turned OFF, never frozen, so regeneration stays fast",
            "Repeated isolation keeps the original saved state",
            "LISOFF restores everything, including the current layer"],
  usage="Load with APPLOAD. Type LISO and select objects whose layers you want to keep visible. Type LISOFF to restore."),
 dict(slug="text-case", cat="lisp", tier="free", price=0, icon="text",
  name="TextCase — Upper, Lower and Title Case",
  short="Convert selected TEXT and MTEXT to UPPER, lower or Title Case in one pass. Formatted MTEXT is skipped and reported so its formatting can never break.",
  ar="يحوّل النصوص المحددة إلى حروف كبيرة أو صغيرة أو عنوانية دفعة واحدة، ويتخطى النصوص المنسقة حماية لها.",
  file="downloads/TextCase.lsp", command="TCASE", version="1.0.0",
  features=["UPPER, lower and Title Case options",
            "Handles TEXT and plain MTEXT",
            "Formatted MTEXT is skipped and counted in the report",
            "One UNDO group reverses the whole conversion"],
  usage="Load with APPLOAD, type TCASE, choose Upper, Lower or Title, then select the texts."),

 dict(slug="area-label", cat="lisp", tier="free", price=0, icon="calc",
  name="AreaLabel — Label Closed Areas in Square Metres",
  short="Pick a closed polyline, circle, ellipse or hatch and place an area label such as A = 12.00 m2, with an optional perimeter line. Tested in AutoCAD 2026 on a 4 x 3 m rectangle: area 12.00 m2, perimeter 14.00 m.",
  ar="اختر حدوداً مغلقة وضع تسمية مساحتها بالمتر المربع مع سطر محيط اختياري. اختُبر في أوتوكاد 2026 على مستطيل 4×3 فأعطى 12.00 م2 ومحيط 14.00 م.",
  file="downloads/AreaLabel.lsp", command="ALAB", version="1.0.0",
  features=["Works on closed LWPOLYLINE, POLYLINE, CIRCLE, ELLIPSE and HATCH",
            "Optional perimeter line, toggled with the Perimeter keyword",
            "Open or invalid objects are skipped with a reason, never a crash",
            "Repeat labelling in one run; one UNDO group; drawing never saved automatically",
            "Tested in AutoCAD 2026: 4 x 3 m rectangle labelled A = 12.00 m2"],
  usage="Load with APPLOAD, type ALAB, pick a closed object, then pick where the label goes. Areas assume drawing units are metres. Label height follows your current TEXTSIZE, so set it before labelling."),
 dict(slug="coord-label", cat="lisp", tier="free", price=0, icon="ruler",
  name="CoordLabel — Label Point Coordinates with a Leader",
  short="Click any point and place a leader label showing its X and Y coordinates to three decimals, for setting-out, grid references and survey points. Tested in AutoCAD 2026.",
  ar="انقر أي نقطة وضع تسمية إحداثياتها X وY بثلاث خانات عشرية مع خط إشارة، لأعمال التوقيع ونقاط المساحة. اختُبر في أوتوكاد 2026.",
  file="downloads/CoordLabel.lsp", command="XYLAB", version="1.0.0",
  features=["Leader line from the picked point to the label",
            "X and Y to three decimals in the current UCS",
            "Repeat labelling in one run; Enter or Esc finishes",
            "One UNDO group; drawing never saved automatically",
            "Tested in AutoCAD 2026 with picked points"],
  usage="Load with APPLOAD, type XYLAB, click the point to label, then click the label position. Label height follows your current TEXTSIZE."),
 dict(slug="text-find-replace", cat="lisp", tier="free", price=0, icon="text",
  name="TextFindReplace — Find and Replace in All Drawing Text",
  short="Replace a word or phrase across selected TEXT and MTEXT, or the whole current space, with a changed/skipped report. Formatted MTEXT is skipped to protect its formatting. Tested in AutoCAD 2026.",
  ar="استبدل كلمة أو عبارة في كل نصوص المخطط دفعة واحدة مع تقرير بالمعدّل والمتخطّى، وحماية للنصوص المنسقة. اختُبر في أوتوكاد 2026.",
  file="downloads/TextFindReplace.lsp", command="TFR", version="1.0.0",
  features=["Selection scope or whole current space with the All keyword",
            "Case-sensitive replacement, stated before you run it",
            "Formatted MTEXT and locked-layer text skipped and reported",
            "Reports objects changed and total replacements made",
            "One UNDO group reverses the whole run",
            "Tested in AutoCAD 2026: HALL replaced by MAJLIS across the drawing"],
  usage="Load with APPLOAD, type TFR, enter the text to find and its replacement, then choose All or select the texts."),
 dict(slug="poly-close", cat="lisp", tier="free", price=0, icon="blocks",
  name="PolyClose — Close Open Polylines in Bulk",
  short="Close every open LWPOLYLINE in your selection or the whole current space before area and quantity work, with an already-closed and skipped report. Tested in AutoCAD 2026.",
  ar="أغلق كل البوليلاينات المفتوحة دفعة واحدة قبل حساب المساحات والحصر، مع تقرير بالمغلق والمتخطّى. اختُبر في أوتوكاد 2026.",
  file="downloads/PolyClose.lsp", command="PCLOSE", version="1.0.0",
  features=["Selection scope or whole current space with the All keyword",
            "Already-closed polylines left untouched and counted",
            "Old-style POLYLINE and locked-layer objects skipped and reported",
            "Preserves other polyline flags such as linetype generation",
            "One UNDO group; drawing never saved automatically",
            "Tested in AutoCAD 2026: open polyline closed, flag verified"],
  usage="Load with APPLOAD, type PCLOSE, choose All or Select. Run it before measuring room areas so boundaries are truly closed."),
 dict(slug="dimmaster-pro", cat="lisp", tier="premium", price=19, icon="dim", status="soon",
  name="DimMaster Pro — Print-Scale Calculator and Dimension Audit",
  short="The professional edition: automatic print-scale calculation from plot scale and paper text height, saved presets, filtering by type/layer/style, manual-text audit with zoom-to-fix, and dimension-chain closure checking.",
  ar="النسخة الاحترافية: حاسبة مقياس طباعة، بريسيتات محفوظة، فلترة، فحص النصوص اليدوية، والتحقق من إغلاق سلاسل الأبعاد.",
  command="KDIMPRO", version="in development",
  features=["Print-scale calculator: enter plot scale and desired paper text height in mm",
            "Saved presets for your sheet sizes and office standard",
            "Filter dimensions by type, layer, style or manual-text status before acting",
            "Manual-text audit: list, zoom to each, reset to true value with confirmation",
            "Dimension-chain closure check: chain sum versus overall dimension",
            "Duplicate and overlapping dimension detection"],
  usage="In development. Join the waiting list on the checkout page and we will email you at launch with an early-bird price."),
 dict(slug="autocad-toolkit-pro", cat="lisp", tier="premium", price=29, icon="toolbox", status="soon",
  name="AutoCAD Productivity Toolkit Pro",
  short="A professional command toolkit for architectural drafting: drawing checks, layer discipline, walls, doors, windows, stairs, grids, room labels, schedules, counting, areas and plot preparation — one loaded file, sixteen commands.",
  ar="حزمة أوامر احترافية للرسم المعماري: فحص، طبقات، جدران، أبواب، نوافذ، سلالم، محاور، جداول، حصر، ومساحات.",
  command="16 commands", version="in testing",
  features=["Pre-delivery drawing check: Layer 0, duplicates, open polylines, overridden dimensions",
            "Fast architectural drawing: walls, doors, windows, stairs, grids",
            "Room labels with areas, door/window schedules, block counting",
            "Cleanup and ByLayer discipline tools with confirmation before any deletion",
            "Every command UNDO-grouped; nothing is saved automatically"],
  usage="In final testing on real projects. Join the waiting list to be notified at launch."),
 dict(slug="quantity-takeoff-pro", cat="lisp", tier="premium", price=24, icon="calc", status="soon",
  name="Quantity Takeoff Assistant Pro",
  short="Measure closed boundaries, block counts and layer lengths inside AutoCAD software and export a structured takeoff table you can price in Excel — with source tracing and disorder warnings.",
  ar="حصر كميات من داخل الأوتوكاد: مساحات، أعداد بلوكات، أطوال طبقات، وتصدير جدول جاهز للتسعير مع تتبع المصدر.",
  command="QTO", version="in development",
  features=["Room areas from closed boundaries with labels",
            "Door, window and sanitary counts by block",
            "Wall lengths and net areas with opening deductions",
            "Warnings for Layer 0, open boundaries and overridden dimensions",
            "Export to a structured table for Excel pricing"],
  usage="In development. Join the waiting list on the checkout page."),
 dict(slug="blocks-essentials", cat="blocks", tier="free", price=0, icon="blocks",
  name="Essential Architectural Blocks — Free DXF Library",
  short="Nine clean metric blocks in one DXF: door with swing, window, WC, washbasin, double bed, dining table for six, north arrow, section marker and grid bubble with attribute.",
  ar="تسعة بلوكات معمارية نظيفة بالمتر في ملف DXF واحد: باب، نافذة، حمام، مغسلة، سرير، طاولة، سهم شمال، علامة قطاع، وفقاعة محور.",
  file="downloads/blocks-essentials.dxf", command="INSERT / DesignCenter", version="1.0.0",
  features=["Metric units (metres), drawn clean on Layer 0 for ByLayer control",
            "DOOR-80, WINDOW-120, WC, WASHBASIN, BED-DOUBLE, TABLE-6",
            "NORTH-ARROW, SECTION-MARKER, GRID-BUBBLE with editable attribute",
            "Each block inserted once in a labelled grid so you can preview before use"],
  usage="Open the DXF, or use DesignCenter (Ctrl+2) / INSERT to bring blocks into your drawing. Scale is 1 unit = 1 metre."),
 dict(slug="architectural-blocks-mega", cat="blocks", tier="premium", price=14, icon="blocks", status="soon",
  name="Architectural Blocks Mega Pack",
  short="A large organised library: doors, windows, kitchens, bathrooms, furniture, vehicles, people, trees, symbols and title-block elements, in metric units with consistent layers.",
  ar="مكتبة بلوكات معمارية كبيرة منظمة: أبواب، نوافذ، مطابخ، حمامات، أثاث، سيارات، أشجار، ورموز، بوحدات مترية وطبقات موحدة.",
  command="DXF / DWG library", version="in preparation",
  features=["Hundreds of blocks organised by category folders",
            "Metric units, consistent layer and colour discipline",
            "Preview sheet for every category",
            "Free updates for one year"],
  usage="In preparation. Join the waiting list to be notified at launch."),
 dict(slug="structural-details-pack", cat="blocks", tier="premium", price=19, icon="beam", status="soon",
  name="Structural Details and Symbols Pack",
  short="Reinforcement symbols, section markers, footing and column details, stair details and structural annotation blocks for execution drawings.",
  ar="رموز وتفاصيل إنشائية: تسليح، قطاعات، قواعد، أعمدة، سلالم، وبلوكات ترميز للرسومات التنفيذية.",
  command="DXF / DWG library", version="in preparation",
  features=["Rebar symbols and bending shapes",
            "Footing, column and beam typical details",
            "Stair and slab edge details",
            "Annotation and section marker blocks"],
  usage="In preparation. Join the waiting list to be notified at launch."),
 dict(slug="sample-villa-plan", cat="plans", tier="free", price=0, icon="plan",
  name="Sample Villa Floor Plan — Free DXF",
  short="A clean generic single-storey villa plan, about 12 × 10 m: living, kitchen, two bedrooms, bath and WC, with door swings, windows, dimensions and north arrow. A free sample for study and layout reference.",
  ar="مخطط فلة دور واحد نموذجي نظيف حوالي 12×10 م: معيشة، مطبخ، غرفتان، حمام، مع أبعاد وسهم شمال. عينة مجانية للدراسة.",
  file="downloads/sample-villa-plan.dxf", command="DXF, metres", version="1.0.0",
  features=["Double-line walls with door gaps and swings",
            "Room labels, windows, overall dimensions and north arrow",
            "Metric units, ready to open and measure",
            "Free sample for study — not a construction document"],
  usage="Download and open in AutoCAD software or any DXF viewer. Use it to study layout, layers and dimensioning, then adapt the method to your own project."),
 dict(slug="villa-plans-collection", cat="plans", tier="premium", price=39, icon="plan", status="soon",
  name="Villa Plans Collection — Editable DXF/DWG",
  short="A collection of editable villa floor plans in several sizes and layouts, with clean layers and dimensions, ready to adapt to your land and local requirements with a licensed engineer.",
  ar="مجموعة مخططات فلل قابلة للتعديل بمقاسات وتوزيعات متعددة، بطبقات وأبعاد نظيفة، جاهزة للتكييف مع أرضك واشتراطات منطقتك.",
  command="DXF / DWG", version="in preparation",
  features=["Multiple villa sizes and layout styles",
            "Clean layers, dimensions and room labels",
            "Editable files, not locked PDFs",
            "Adaptation notes for plot size and orientation"],
  usage="In preparation. Join the waiting list, or order a custom plan below."),
 dict(slug="custom-plan-service", cat="plans", tier="premium", price=99, icon="pencil", status="order",
  name="Custom Floor Plan Design Service",
  short="Send your plot dimensions, orientation, required rooms and local constraints, and receive an original editable floor plan designed for your land, with dimensions and a revision round.",
  ar="أرسل أبعاد أرضك واتجاهها والغرف المطلوبة واشتراطاتك، واستلم مخططاً أصلياً قابلاً للتعديل مصمماً لأرضك مع جولة تعديل.",
  command="Design service", version="by order",
  features=["Original layout designed for your plot, not a copied plan",
            "Editable DXF/DWG with dimensions and labels",
            "One revision round included",
            "Clear assumptions stated; structural design and permits remain with your local licensed engineer"],
  usage="Use the checkout/order page to send your plot details. We reply with confirmation, price and delivery time before any payment."),
]

CATS = {
 "lisp":   ("AutoLISP Routines & Add-ons", "ليسبات وإضافات أوتوكاد",
            "Original AutoLISP routines that automate dimensioning, counting, layers, text and quantity work inside AutoCAD software."),
 "blocks": ("AutoCAD Blocks Libraries", "مكتبات بلوكات أوتوكاد",
            "Clean metric block libraries for architectural and structural drafting, organised and ready to insert."),
 "plans":  ("Floor Plans & Engineering Projects", "مخططات ومشاريع هندسية",
            "Editable floor plans and design services with clean layers and dimensions, ready to adapt with your local engineer."),
}

ARTICLES = [
 dict(slug="how-to-install-autolisp", title="How to Install and Run an AutoLISP Routine in AutoCAD Software",
  desc="Step-by-step APPLOAD guide: load a .lsp file once, add it to Startup Suite so it loads with every drawing, and fix the common Unknown command error.",
  ar="شرح تحميل ملف ليسب بأمر APPLOAD وإضافته إلى Startup Suite ليُحمَّل مع كل ملف، وحل خطأ Unknown command.",
  body=[
   ("What an AutoLISP file is", "An AutoLISP routine is a plain-text program with the .lsp extension. When you load it into AutoCAD software it defines one or more new commands that you type on the command line, exactly like built-in commands. Because the file is plain text, you can open it in Notepad and read what it does before you ever run it — a good habit with any routine you download."),
   ("Load it once with APPLOAD", "Type APPLOAD and press Enter. In the dialog, browse to the .lsp file, select it and press Load. A message on the command line confirms the load, and most professional routines print their command name there. Close the dialog and type the command. If you see Unknown command, the file did not load: check that you selected the .lsp file itself, not a zip archive, and that no security prompt is waiting for your answer."),
   ("Make it permanent with Startup Suite", "Loading once only lasts for the current session. To load a routine with every drawing, open APPLOAD again, press the Startup Suite Contents button, choose Add, and select the same .lsp file. From then on AutoCAD loads it automatically. Keep the file in a stable folder — if you move or delete it, the Startup Suite entry points at nothing and the command disappears."),
   ("Security prompts and trusted locations", "Modern AutoCAD versions may ask before loading code from outside trusted locations. Choose Always Load only for files from sources you trust, and consider adding your routines folder under Options, Files, Trusted Locations. Never load a routine you cannot read or whose source you do not know."),
   ("Test on a copy first", "Before using any new routine on a live project, open a copy of a drawing, run the command, and check the result. Good routines group their work into a single UNDO step and never save your file for you. If a routine deletes or modifies many objects without asking, treat that as a warning sign."),
  ]),

 dict(slug="measure-room-areas-autocad", title="How to Measure and Label Room Areas in AutoCAD Software",
  desc="Close your room boundaries, label each area in square metres, add perimeters for skirting and finishes, and avoid the open-polyline trap that silently breaks area totals.",
  ar="أغلق حدود الغرف، سمِّ مساحة كل غرفة بالمتر المربع، وأضف المحيط لحساب الوزرات والتشطيبات، وتجنب فخ البوليلاين المفتوح.",
  body=[
   ("Start with closed boundaries", "Area measurement is only as honest as the boundary behind it. A room outline drawn as separate lines, or a polyline that looks closed but is not, will either refuse to report an area or report the wrong one. Before measuring, close every boundary: select the room outlines and run PolyClose, which closes open lightweight polylines in bulk and reports any it had to skip."),
   ("Label the area where people read it", "With boundaries closed, pick each room and place its label inside it. AreaLabel writes the area in square metres assuming your drawing units are metres, so check units first — a millimetre drawing labelled as metres is wrong by a factor of a million. Set TEXTSIZE to your label height before you start, because the label follows it."),
   ("Perimeter is a quantity too", "Toggle the perimeter line on and the same pick also reports the boundary length. Perimeter drives skirting boards, wall finishes, cornices and paint edges, so one pass around the plan gives you both the floor area and the wall run for every room."),
   ("Check one room by hand", "Whatever tool you use, verify one room with a hand calculation or the built-in AREA command before trusting the set. A 4 by 3 metre room must read 12.00 square metres with a 14.00 metre perimeter. That thirty-second check is what separates a measured drawing from a decorated one."),
   ("Keep labels as data, not decoration", "Area labels placed as plain text go stale when the design changes. Re-run the labelling after any wall moves, and delete the old labels in the same pass. For schedules that must stay live, use fields or a takeoff tool — and still hand-check one room."),
  ]),
 dict(slug="dimension-style-guide", title="Dimension Styles Explained: DIMSCALE, Text Height and Arrow Size",
  desc="How DIMSCALE, DIMTXT and DIMASZ interact, why changing one value can double-scale your dimensions, and how to set a dimension style that plots clearly at any scale.",
  ar="شرح تفاعل DIMSCALE وارتفاع النص وحجم السهم، ولماذا قد تتضاعف الأبعاد، وكيف تضبط ستايلاً واضحاً عند الطباعة.",
  body=[
   ("The three values that control size", "Three dimension variables decide how big your dimensions appear. DIMTXT is the text height, DIMASZ is the arrow size, and DIMSCALE is an overall multiplier applied to text, arrows, gaps and offsets together. The plotted text height is DIMTXT multiplied by DIMSCALE and then divided by your plot scale — which is why the same style can look perfect in one drawing and tiny in another."),
   ("The double-scaling trap", "If dimensions look small and you multiply both DIMSCALE and DIMTXT by 1.5, the text grows by 2.25 times, not 1.5. Change one control at a time: use DIMSCALE for overall size, and touch DIMTXT or DIMASZ only when text or arrows need extra emphasis relative to everything else."),
   ("Work backwards from the paper", "Decide the text height you want on the printed sheet first — 2.5 to 3.5 mm is a comfortable range for most architectural sheets. Multiply by the plot scale denominator: at 1:100, 3 mm on paper means 0.30 m in model space. Set DIMTXT and DIMSCALE so their product equals that model height, and your dimensions will plot at exactly the size you chose."),
   ("Overrides versus styles", "Changing a dimension's properties writes an override on that single dimension; changing the style changes every dimension that uses it. Overrides are the right tool when one area of a plan needs bigger dimensions, while a dedicated style is cleaner when a whole sheet shares the setting. Tools like DimMaster let you do either deliberately, instead of by accident."),
   ("Keep one office standard", "Pick one text height, one arrow size and two decimal places for metres, write them down, and make every project start from that template. Consistency is what makes a set of drawings look professional before anyone reads a single number."),
  ]),
 dict(slug="plot-scale-text-height", title="Plot Scale and Text Height: A Practical Table for Architectural Sheets",
  desc="Model-space text heights for common plot scales, how to compute them for any scale, and how annotative scaling changes the calculation.",
  ar="جدول ارتفاعات النص في الموديل لمقاييس طباعة شائعة وطريقة حسابها لأي مقياس، وأثر الشرح الـAnnotative.",
  body=[
   ("The one formula you need", "Model text height equals paper text height multiplied by the scale denominator. For 3 mm text on paper: at 1:50 you need 0.15 m in model space, at 1:100 you need 0.30 m, and at 1:200 you need 0.60 m. The same formula applies to dimension text, room labels and notes — only the paper height changes by importance: titles larger, notes smaller."),
   ("A practical table", "For 2.5 mm paper text, model heights are 0.125 m at 1:50, 0.25 m at 1:100 and 0.50 m at 1:200. For 3.5 mm titles they are 0.175 m, 0.35 m and 0.70 m. Print a test sheet at 100 percent and measure the text with a ruler; screens lie about size, paper does not."),
   ("When one drawing has several scales", "Details at 1:20 and plans at 1:100 in the same file need different model heights. Either use separate dimension styles per scale, place dimensions in paper space, or use annotative text and dimensions, which store a paper height and scale themselves per viewport. Annotative objects are elegant but must be managed: a dimension with the wrong annotation scale simply will not appear in that viewport."),
   ("Fixing a sheet that plots too small", "If a finished plan plots with unreadable dimensions, do not redraw them. Select the plan, take only its dimensions, and apply an overall scale factor equal to the ratio between the height you need and the height you have. That is exactly the job DimMaster was built for, and it leaves every other object untouched."),
  ]),
 dict(slug="blocks-library-guide", title="Building a Clean AutoCAD Blocks Library That Stays Organised",
  desc="Units, Layer 0 discipline, naming, attributes and preview sheets: how to build a block library your whole office can use without surprises.",
  ar="بناء مكتبة بلوكات نظيفة: الوحدات، طبقة صفر، التسمية، الخصائص، وورقة المعاينة، حتى يستخدمها فريقك دون مفاجآت.",
  body=[
   ("Units first, always", "Decide that one unit equals one metre and set block units accordingly. Most block-library pain comes from mixing millimetre blocks into metre drawings, which inserts a door one thousand times too large. A library drawn in metres, inserted into a metre drawing, needs no scaling thought at all."),
   ("Draw on Layer 0, colour ByLayer", "Geometry inside a block should sit on Layer 0 with colour and linetype set to ByLayer. The block then adopts the layer you insert it on, so doors take the door layer's colour and weight automatically. Blocks drawn on named layers drag those layers into every drawing that uses them."),
   ("Names that sort themselves", "Name blocks by category and size: DOOR-80, DOOR-100, WINDOW-120, WC-WALLHUNG. Sorted alphabetically, the library reads like a catalogue, and counting tools report quantities you can schedule directly. Avoid names like block1 or New Block (2) — they are uncountable and unsearchable."),
   ("Attributes for anything you schedule", "Grid bubbles, door tags and room labels should carry attributes, so the value is data, not loose text. Attribute data can be counted, extracted and checked; loose text can only be read by eye."),
   ("A preview sheet for every category", "Insert each block once in a labelled grid inside the library file. Anyone opening the file sees exactly what is inside before inserting anything, and the same sheet becomes your catalogue image. Every CAD Lisp block pack ships this way."),
  ]),
 dict(slug="layer-standards", title="Layer Standards for Architectural Drawings: A Simple System That Works",
  desc="A practical layer naming system by discipline and element, colour and lineweight hierarchy, and how to clean a drawing that grew without one.",
  ar="نظام طبقات عملي حسب التخصص والعنصر، مع تسلسل ألوان وسماكات، وكيفية تنظيف مخطط نما دون نظام.",
  body=[
   ("Name by discipline and element", "A layer name should answer two questions: whose is it, and what is it? WALL, DOOR, WINDOW, DIMENSION, TEXT, GRID and FURNITURE cover most architectural plans. Add a prefix when disciplines share a file. What matters is not the exact names but that every project uses the same ones, so templates, blocks and routines work everywhere."),
   ("Colour is lineweight in disguise", "With a CTB plot style, layer colour decides printed lineweight. Build a hierarchy: cut walls heaviest, doors and windows medium, dimensions and text light, hatches lightest. If everything plots at one weight, the drawing reads flat no matter how well it is drawn."),
   ("Layer 0 is not a filing cabinet", "Geometry left on Layer 0 cannot be isolated, frozen per viewport, or counted by discipline. In inherited drawings it is common to find most of the plan on Layer 0; moving walls, doors and dimensions to their layers is the single highest-value cleanup you can do, and it makes every later operation — isolation, counting, plotting — reliable."),
   ("Clean in passes, with confirmation", "Clean a drawing in this order: purge unused definitions, fix Layer 0 geometry, unify duplicate-meaning layers, remove exact duplicate lines, then check dimensions for manual text overrides. Each pass should report what it will change and ask before deleting. A cleanup that silently deletes is worse than the disorder it fixes."),
  ]),
 dict(slug="clean-dwg-checklist", title="The Pre-Delivery DWG Checklist: 12 Checks Before You Send a Drawing",
  desc="Duplicates, open polylines, overridden dimensions, Layer 0, units, purge, audit and plot preview — the checks that protect your reputation with clients.",
  ar="قائمة فحص قبل تسليم أي مخطط: التكرار، البوليلاين المفتوح، الأبعاد اليدوية، الوحدات، والتنظيف، ومعاينة الطباعة.",
  body=[
   ("Geometry checks", "Run AUDIT and fix what it reports. Look for exact duplicate lines stacked on each other — they plot darker and corrupt quantities. Check that room boundaries are closed polylines if areas were measured from them, and that nothing important sits on Layer 0 or the non-plotting Defpoints layer."),
   ("Dimension checks", "Search for dimensions whose text was typed manually instead of showing the measured value. A manual override survives every later edit and quietly becomes a lie. Either reset it to the true value or make sure the design still matches it. Check that dimension chains add up to the overall dimension."),
   ("File hygiene", "Confirm units are metres and insertion scale is set, purge unused blocks, layers and styles, and remove leftover geometry from other projects copied in by accident. Check the drawing opens without missing fonts, xrefs or images on a machine that is not yours."),
   ("Plot preview is the real test", "Preview every sheet at final size. Read the smallest text, check lineweight hierarchy, confirm the title block data, date and revision are current, and make sure nothing is clipped by the sheet edge. The client judges the PDF, not your model space."),
   ("Keep the native file honest", "Send the DWG only when the agreement says so, and keep an untouched archive copy of exactly what was sent, with its date. When a question comes back months later, that archive is your evidence."),
  ]),
]

CATSHORT = {"lisp":"AutoLISP","blocks":"Blocks","plans":"Plans"}

CATSHORT_AR = {"lisp": "ليسب", "blocks": "بلوكات", "plans": "مخططات"}
CATDESC_AR = {
 "lisp": "ليسبات AutoLISP أصلية تؤتمت الأبعاد والحصر والطبقات والنصوص وحساب الكميات داخل برنامج أوتوكاد.",
 "blocks": "مكتبات بلوكات نظيفة بالمتر للرسم المعماري والإنشائي، منظمة وجاهزة للإدراج.",
 "plans": "مخططات قابلة للتعديل وخدمات تصميم بطبقات وأبعاد نظيفة، جاهزة للتكييف مع مهندسك المحلي.",
}

# Arabic product content: slug -> (name, features, usage). Short description is p["ar"].
AR_PRODUCTS = {
 "dimmaster": ("DimMaster — التحكم الكامل في الأبعاد",
  ["لا تُمسّ إلا عناصر الأبعاد DIMENSION داخل تحديدك — الجدران والنصوص والبلوكات تُتجاهل",
   "تطبيق ستايل أبعاد موجود، أو إنشاء ستايل جديد منسوخ بأمانة من ستايل أساسي",
   "نقل الأبعاد إلى طبقة موجودة أو إنشاء طبقة جديدة مخصصة بلون تختاره",
   "معامل مقياس عام للطباعة مع معاملين إضافيين للنص والسهم، وبريسيتات من 50% إلى 200%",
   "التحكم في الخانات العشرية، والحذف بتأكيد، ووضع التحديد فقط",
   "أبعاد الطبقات المقفلة والأبعاد الـAnnotative تُتخطى ويُبلَّغ عنها، ونص البعد اليدوي لا يُغيَّر أبداً",
   "العملية كلها مجموعة UNDO واحدة، والملف لا يُحفظ تلقائياً أبداً"],
  "اكتب APPLOAD وحمّل Khaled-DimMaster.lsp ثم اكتب KDIM. حدّد منطقة المخطط (نافذة أو تقاطع أو تحديد مسبق أو اكتب ALL)، راجع الملخص في النافذة، اختر الإجراء واضغط Execute. أضف الملف إلى Startup Suite في APPLOAD ليُحمَّل مع كل ملف."),
 "total-length": ("TotalLength — مجموع أطوال العناصر المحددة",
  ["يعمل على LINE وLWPOLYLINE وPOLYLINE وARC وCIRCLE وELLIPSE وSPLINE",
   "يعرض مجموع الأطوال بوحدات الرسم وعدد العناصر وتفصيلاً حسب النوع",
   "مثالي لمسارات الكابلات والمواسير وأطوال الجدران وفحص الكميات",
   "قراءة فقط وآمن على أي مخطط"],
  "حمّله بـAPPLOAD، اكتب TLEN، حدّد العناصر، واضغط Enter. يظهر المجموع في سطر الأوامر."),
 "block-counter": ("BlockCounter — عدّ البلوكات بالاسم",
  ["وضع التحديد أو كامل المساحة الحالية",
   "البلوكات الديناميكية تُعدّ باسمها الفعلي لا بالأسماء المجهولة",
   "تقرير مرتب: الأكثر استخداماً أولاً",
   "قراءة فقط؛ مثالي قبل الجداول وحصر الكميات"],
  "حمّله بـAPPLOAD، اكتب BCNT، واختر All أو Selection. اقرأ تقرير العدّ المرتب في سطر الأوامر (اضغط F2 للقائمة الكاملة)."),
 "layer-isolate": ("LayerIsolate — عزل الطبقات واستعادتها",
  ["يتذكر الحالة الدقيقة لكل طبقة قبل العزل",
   "الطبقات الأخرى تُطفأ OFF ولا تُجمَّد أبداً، فيبقى التجديد سريعاً",
   "العزل المتكرر يحتفظ بالحالة الأصلية المحفوظة",
   "أمر LISOFF يعيد كل شيء بما فيه الطبقة الحالية"],
  "حمّله بـAPPLOAD. اكتب LISO وحدّد العناصر التي تريد إبقاء طبقاتها ظاهرة. اكتب LISOFF للاستعادة."),
 "text-case": ("TextCase — حروف كبيرة وصغيرة وعنوانية",
  ["خيارات UPPER وlower وTitle Case",
   "يتعامل مع TEXT وMTEXT العادي",
   "نص MTEXT المنسق يُتخطى ويُحسب في التقرير",
   "مجموعة UNDO واحدة تعكس التحويل كله"],
  "حمّله بـAPPLOAD، اكتب TCASE، اختر Upper أو Lower أو Title، ثم حدّد النصوص."),
 "area-label": ("AreaLabel — تسمية المساحات المغلقة بالمتر المربع",
  ["يعمل على LWPOLYLINE وPOLYLINE وCIRCLE وELLIPSE وHATCH المغلقة",
   "سطر محيط اختياري يُفعَّل بكلمة Perimeter",
   "العناصر المفتوحة أو غير الصالحة تُتخطى مع ذكر السبب، دون أي عطل",
   "تسمية متكررة في تشغيل واحد؛ مجموعة UNDO واحدة؛ الملف لا يُحفظ تلقائياً",
   "اختُبر في أوتوكاد 2026: مستطيل 4×3 م سُمّي A = 12.00 m2"],
  "حمّله بـAPPLOAD، اكتب ALAB، اختر عنصراً مغلقاً، ثم اختر موضع التسمية. المساحات تفترض أن وحدات الرسم بالمتر. ارتفاع التسمية يتبع TEXTSIZE الحالي، فاضبطه قبل التسمية."),
 "coord-label": ("CoordLabel — تسمية إحداثيات النقاط بخط إشارة",
  ["خط إشارة من النقطة المختارة إلى التسمية",
   "قيمتا X وY بثلاث خانات عشرية في نظام UCS الحالي",
   "تسمية متكررة في تشغيل واحد؛ Enter أو Esc للإنهاء",
   "مجموعة UNDO واحدة؛ الملف لا يُحفظ تلقائياً",
   "اختُبر في أوتوكاد 2026 بنقاط منقورة بالماوس"],
  "حمّله بـAPPLOAD، اكتب XYLAB، انقر النقطة المراد تسميتها، ثم انقر موضع التسمية. ارتفاع التسمية يتبع TEXTSIZE الحالي."),
 "text-find-replace": ("TextFindReplace — البحث والاستبدال في كل نصوص المخطط",
  ["نطاق التحديد أو كامل المساحة الحالية بكلمة All",
   "استبدال حساس لحالة الأحرف، يُعلن قبل التشغيل",
   "نص MTEXT المنسق ونص الطبقات المقفلة يُتخطى ويُبلَّغ عنه",
   "يعرض عدد العناصر المعدّلة ومجموع الاستبدالات",
   "مجموعة UNDO واحدة تعكس التشغيل كله",
   "اختُبر في أوتوكاد 2026: استُبدلت HALL بـMAJLIS في المخطط كله"],
  "حمّله بـAPPLOAD، اكتب TFR، أدخل النص المطلوب واستبداله، ثم اختر All أو حدّد النصوص."),
 "poly-close": ("PolyClose — إغلاق البوليلاينات المفتوحة دفعة واحدة",
  ["نطاق التحديد أو كامل المساحة الحالية بكلمة All",
   "البوليلاينات المغلقة أصلاً لا تُمسّ وتُحسب",
   "عناصر POLYLINE القديمة والطبقات المقفلة تُتخطى ويُبلَّغ عنها",
   "يحافظ على باقي أعلام البوليلاين مثل توليد نوع الخط",
   "مجموعة UNDO واحدة؛ الملف لا يُحفظ تلقائياً",
   "اختُبر في أوتوكاد 2026: أُغلق بوليلاين مفتوح وتم التحقق من العلم"],
  "حمّله بـAPPLOAD، اكتب PCLOSE، واختر All أو Select. شغّله قبل قياس مساحات الغرف حتى تكون الحدود مغلقة فعلاً."),
 "dimmaster-pro": ("DimMaster Pro — حاسبة مقياس الطباعة وفحص الأبعاد",
  ["حاسبة مقياس طباعة: أدخل مقياس اللوحة وارتفاع نص الورق المطلوب بالمليمتر",
   "بريسيتات محفوظة لمقاسات لوحاتك ومعيار مكتبك",
   "فلترة الأبعاد حسب النوع أو الطبقة أو الستايل أو حالة النص اليدوي قبل التنفيذ",
   "فحص النصوص اليدوية: قائمة، انتقال لكل بعد، وإعادة للقيمة الحقيقية بتأكيد",
   "التحقق من إغلاق سلسلة الأبعاد: مجموع السلسلة مقابل البعد الكلي",
   "كشف الأبعاد المكررة والمتداخلة"],
  "قيد التطوير. انضم لقائمة الانتظار في صفحة الطلب وسنراسلك عند الإطلاق بسعر مبكر."),
 "autocad-toolkit-pro": ("حزمة الإنتاجية الاحترافية لأوتوكاد",
  ["فحص المخطط قبل التسليم: طبقة صفر، تكرارات، بوليلاينات مفتوحة، أبعاد معدّلة يدوياً",
   "رسم معماري سريع: جدران، أبواب، نوافذ، سلالم، محاور",
   "تسميات غرف بالمساحات، جداول أبواب ونوافذ، وعدّ بلوكات",
   "أدوات تنظيف وانضباط ByLayer مع تأكيد قبل أي حذف",
   "كل أمر ضمن مجموعة UNDO؛ لا شيء يُحفظ تلقائياً"],
  "في الاختبار النهائي على مشاريع حقيقية. انضم لقائمة الانتظار ليصلك إشعار الإطلاق."),
 "quantity-takeoff-pro": ("مساعد حصر الكميات الاحترافي",
  ["مساحات الغرف من حدود مغلقة مع تسميات",
   "أعداد الأبواب والنوافذ والأدوات الصحية بالبلوك",
   "أطوال الجدران ومساحاتها الصافية مع خصم الفتحات",
   "تحذيرات لطبقة صفر والحدود المفتوحة والأبعاد المعدّلة يدوياً",
   "تصدير إلى جدول منظم للتسعير في إكسل"],
  "قيد التطوير. انضم لقائمة الانتظار في صفحة الطلب."),
 "blocks-essentials": ("البلوكات المعمارية الأساسية — مكتبة DXF مجانية",
  ["وحدات مترية (متر)، مرسومة نظيفة على طبقة صفر للتحكم بـByLayer",
   "DOOR-80 وWINDOW-120 وWC وWASHBASIN وBED-DOUBLE وTABLE-6",
   "NORTH-ARROW وSECTION-MARKER وGRID-BUBBLE بخاصية قابلة للتحرير",
   "كل بلوك مدرج مرة في شبكة مسماة لمعاينته قبل الاستخدام"],
  "افتح ملف DXF، أو استخدم DesignCenter (Ctrl+2) أو INSERT لإدخال البلوكات إلى مخططك. المقياس: وحدة واحدة = متر واحد."),
 "architectural-blocks-mega": ("حزمة البلوكات المعمارية الكبيرة",
  ["مئات البلوكات منظمة في مجلدات حسب الفئة",
   "وحدات مترية وانضباط موحد في الطبقات والألوان",
   "ورقة معاينة لكل فئة",
   "تحديثات مجانية لمدة سنة"],
  "قيد الإعداد. انضم لقائمة الانتظار ليصلك إشعار الإطلاق."),
 "structural-details-pack": ("حزمة التفاصيل والرموز الإنشائية",
  ["رموز حديد التسليح وأشكال الثني",
   "تفاصيل نموذجية للقواعد والأعمدة والكمرات",
   "تفاصيل السلالم وحواف البلاطات",
   "بلوكات ترميز وعلامات قطاعات"],
  "قيد الإعداد. انضم لقائمة الانتظار ليصلك إشعار الإطلاق."),
 "sample-villa-plan": ("مخطط فلة نموذجي — DXF مجاني",
  ["جدران مزدوجة الخط بفتحات أبواب وأقواس فتح",
   "تسميات غرف ونوافذ وأبعاد كلية وسهم شمال",
   "وحدات مترية، جاهز للفتح والقياس",
   "عينة مجانية للدراسة — ليست مستند تنفيذ"],
  "نزّله وافتحه في برنامج أوتوكاد أو أي عارض DXF. ادرس التوزيع والطبقات والأبعاد، ثم طبّق الأسلوب على مشروعك."),
 "villa-plans-collection": ("مجموعة مخططات الفلل — DXF/DWG قابل للتعديل",
  ["مقاسات فلل وأساليب توزيع متعددة",
   "طبقات وأبعاد وتسميات غرف نظيفة",
   "ملفات قابلة للتعديل، لا ملفات PDF مقفلة",
   "ملاحظات تكييف لمقاس الأرض واتجاهها"],
  "قيد الإعداد. انضم لقائمة الانتظار، أو اطلب مخططاً مخصصاً أدناه."),
 "custom-plan-service": ("خدمة تصميم مخطط مخصص",
  ["توزيع أصلي مصمم لأرضك، لا مخطط منسوخ",
   "ملف DXF/DWG قابل للتعديل بالأبعاد والتسميات",
   "جولة تعديل واحدة مشمولة",
   "افتراضات واضحة معلنة؛ التصميم الإنشائي والتراخيص تبقى لدى مهندسك المحلي المرخص"],
  "استخدم صفحة الطلب لإرسال تفاصيل أرضك. نرد بالتأكيد والسعر ومدة التسليم قبل أي دفع."),
}

LIBRARY = [{'slug': 'a2tx-attributes-to-plain-text', 'title': 'Attributes to Plain Text (A2TX)', 'desc': "Creates a plain TEXT copy of every attribute value in the selected blocks, at the attribute's position and height, and leaves the blocks unchanged.", 'ar': 'ينشئ نسخة نصية عادية TEXT من كل قيمة سمة في البلوكات المحددة، في موضع السمة وارتفاعها نفسهما، ويترك البلوكات دون تغيير.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'block-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Block%20Lisps/Text%20from%20Selected%20Attribute', 'eplisp': 'https://eplisp.com/en/lisp/a2tx-attributes-to-plain-text/', 'cmds': 'A2TX', 'files': 'ATT2TXT-bgol.lsp', 'req': 'AutoCAD (full version; not LT), BricsCAD, ZWCAD. Uses Visual LISP ActiveX (vla/vlax) functions.'}, {'slug': 'attpfromlst-insert-attributed-blocks-from-csv', 'title': 'ATTPFROMLST Attribute Importer', 'desc': 'Inserts one block per line of a CSV/TXT file whose header names the fields, at X,Y(,Z), and fills in the attributes whose tags match the column names.', 'ar': 'يُدرج بلوكًا واحدًا مقابل كل سطر في ملف CSV/TXT يحدد سطره الأول أسماء الحقول، عند الإحداثيات X,Y(,Z)، ويملأ السمات التي تطابق وسومها أسماء الأعمدة.', 'author': 'Thomas Gail Haws (original), Franklin Rodriguez (modifications)', 'license': 'GPL-2.0-only', 'cat': 'block-tools', 'source': 'https://github.com/cyberec20/ATTPFROMLST_LSP/tree/031ace7967c1bd45f39d2f87a3b70a6bcb8b9aa3', 'eplisp': 'https://eplisp.com/en/lisp/attpfromlst-insert-attributed-blocks-from-csv/', 'cmds': 'ATTPFROMLST', 'files': 'ATTPFROMLST.lsp', 'req': 'AutoCAD 2015 or later (full version; uses command-s and ActiveX). The blocks to insert must already be defined in the drawing.'}, {'slug': 'bc-block-count-by-name', 'title': 'Block Count by Name (BC)', 'desc': 'Counts block references in a selection or the whole drawing, grouped by block name with dynamic blocks under their real name, and lists a total.', 'ar': 'يحسب عدد مراجع البلوكات ضمن مجموعة محددة أو في الرسم بأكمله، مجمّعةً بحسب اسم البلوك مع إدراج البلوكات الديناميكية تحت اسمها الحقيقي، ويعرض المجموع الكلي.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'block-tools', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/bc-block-count-by-name/', 'cmds': 'BC', 'files': 'blkcount.lsp', 'req': 'AutoCAD (full version; not LT), Civil 3D; should also work in BricsCAD, which supports ActiveX.'}, {'slug': 'blockscale-scale-at-insertion-point', 'title': 'Scale Each Block at Its Own Base Point', 'desc': 'BLOCKSCALE scales each selected block, TEXT and MTEXT about its own insertion point by one factor, instead of about one common base point as SCALE does.', 'ar': 'يقيس الأمر BLOCKSCALE كل بلوك وTEXT وMTEXT محدد حول نقطة إدراجه الخاصة بمعامل واحد، بدلًا من القياس حول نقطة أساس مشتركة كما يفعل أمر SCALE.', 'author': 'Lance A. Endres', 'license': 'MIT', 'cat': 'block-tools', 'source': 'https://github.com/lendres/CAD-Support-Files/tree/b8303392c64a33077e883f51db54c00f3a710a5a/Support', 'eplisp': 'https://eplisp.com/en/lisp/blockscale-scale-at-insertion-point/', 'cmds': 'BLOCKSCALE', 'files': 'blockscale.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 or later, BricsCAD; does not use ActiveX.'}, {'slug': 'bulkpaste-insert-folder-as-blocks', 'title': 'BULKPASTE', 'desc': 'BULKPASTE inserts every DWG and DXF file from a chosen folder into the current drawing as blocks in a row or column, labeling each with its file name.', 'ar': 'يُدرج الأمر BULKPASTE كل ملفات DWG وDXF من مجلد مختار داخل الرسم الحالي على هيئة بلوكات في صف أو عمود، ويضع على كل منها تسمية باسم ملفه.', 'author': 'KDWorks', 'license': 'GPL-3.0', 'cat': 'block-tools', 'source': 'https://github.com/KDWorks/ACAD_Bulkpaste/tree/30d2d3756b00dd9e2eb8d1930fab5ba6bc65d5e5', 'eplisp': 'https://eplisp.com/en/lisp/bulkpaste-insert-folder-as-blocks/', 'cmds': 'BULKPASTE', 'files': 'BULKPASTE.lsp', 'req': 'AutoCAD on Windows (full version; uses the Windows Shell ActiveX object for the folder picker)'}, {'slug': 'ibnp-insert-block-at-endpoints-intersections', 'title': 'Insert Block at Line Ends/Intersections (IBNP)', 'desc': 'Inserts a chosen block at the endpoints and/or mutual intersections of selected lines, arcs and polylines, placing exactly one block at each point.', 'ar': 'يُدرج بلوكًا مختارًا عند نقاط نهايات الخطوط والأقواس والخطوط المتعددة المحددة و/أو نقاط تقاطعها المتبادلة، بوضع بلوك واحد تمامًا عند كل نقطة.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'block-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Block%20Lisps/Insert%20Block%20on%20Polyline', 'eplisp': 'https://eplisp.com/en/lisp/ibnp-insert-block-at-endpoints-intersections/', 'cmds': 'IBNP', 'files': 'NODEBLK-bgol.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax); the repository says it also targets BricsCAD and ZWCAD.'}, {'slug': 'ibot-insert-block-at-text-points', 'title': 'Insert Block at Text Points (IBOT)', 'desc': 'Inserts a block already defined in the drawing at the insertion point of every selected TEXT or MText, with a fixed scale of 1 and rotation of 0.', 'ar': 'يُدرج بلوكاً مُعرَّفاً مسبقاً في الرسم عند نقطة إدراج كل عنصر TEXT أو MText مُختار، بمقياس ثابت قدره 1 ودوران قدره 0.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'block-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Block%20Lisps/Insert%20Block%20on%20Text', 'eplisp': 'https://eplisp.com/en/lisp/ibot-insert-block-at-text-points/', 'cmds': 'IBOT', 'files': 'TXTBLK-bgol.lsp', 'req': 'AutoCAD (full version; not LT), BricsCAD, ZWCAD. Uses Visual LISP ActiveX (vla/vlax) functions.'}, {'slug': 'ibvx-block-at-polyline-vertices', 'title': 'Insert Block at Vertex Point (IBVX)', 'desc': 'IBVX inserts a named block at every vertex of the selected polylines, useful for placing poles, piles or point symbols along a route.', 'ar': 'يُدرج الأمر IBVX بلوكاً مُسمّى عند كل رأس من رؤوس الخطوط المتعددة (Polylines) المُختارة، وهو مفيد لوضع الأعمدة أو الخوازيق أو رموز النقاط على امتداد مسار.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'block-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858', 'eplisp': 'https://eplisp.com/en/lisp/ibvx-block-at-polyline-vertices/', 'cmds': 'IBVX', 'files': 'VTXBLK-bgol.lsp', 'req': 'AutoCAD (full version; uses ActiveX, so not AutoCAD LT), BricsCAD'}, {'slug': 'mepcount-block-counter-table-csv', 'title': 'MEP Block Counter (MEPCOUNT)', 'desc': 'Counts blocks by name or by name and layer, skips xrefs and anonymous blocks, and can place the result as an AutoCAD table or save it as CSV.', 'ar': 'يعدّ البلوكات حسب الاسم أو حسب الاسم والطبقة، ويتخطى المراجع الخارجية (Xrefs) والبلوكات مجهولة الاسم، ويمكنه وضع النتيجة كجدول AutoCAD أو حفظها بصيغة CSV.', 'author': 'Mohamed Suhail (BuildMEP)', 'license': 'MIT', 'cat': 'block-tools', 'source': 'https://github.com/suhail1987/buildmep-autocad-lisp/tree/ef6583b8166584d302de92c7faf2d6b5cbc2d605', 'eplisp': 'https://eplisp.com/en/lisp/mepcount-block-counter-table-csv/', 'cmds': 'MEPCOUNT', 'files': 'MEPCOUNT.lsp', 'req': 'AutoCAD (full version; not LT); should also work in BricsCAD, GstarCAD and ZWCAD with Visual LISP ActiveX support.'}, {'slug': 'rmba-rotate-blocks-two-point-angle', 'title': 'Rotate Blocks to Two-Point Angle', 'desc': 'RMBA sets the rotation of all selected block references to the angle defined by two picked points, each block turning about its own insertion point.', 'ar': 'يضبط الأمر RMBA دوران جميع مراجع البلوكات المحددة على الزاوية المعرّفة بنقطتين يتم اختيارهما، بحيث يدور كل بلوك حول نقطة إدراجه الخاصة.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'block-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Block%20Lisps/Rotate%20Multiple%20Blocks', 'eplisp': 'https://eplisp.com/en/lisp/rmba-rotate-blocks-two-point-angle/', 'cmds': 'RMBA', 'files': 'ROTBLKS-bgol.lsp', 'req': 'AutoCAD (full version, not LT), BricsCAD; no Express Tools needed.'}, {'slug': 'unmirror-mirrored-blocks-and-lines', 'title': 'Unmirror (UNMIRROR)', 'desc': 'UNMIRROR turns mirrored blocks (negative scale) back to positive scale, repositions their attributes and makes lines run left to right.', 'ar': 'يعيد الأمر UNMIRROR البلوكات المعكوسة (ذات المقياس السالب) إلى مقياس موجب، ويعيد تموضع خصائصها، ويجعل الخطوط تتجه من اليسار إلى اليمين.', 'author': 'Lance A. Endres', 'license': 'MIT', 'cat': 'block-tools', 'source': 'https://github.com/lendres/CAD-Support-Files/tree/b8303392c64a33077e883f51db54c00f3a710a5a', 'eplisp': 'https://eplisp.com/en/lisp/unmirror-mirrored-blocks-and-lines/', 'cmds': 'UNMIRROR', 'files': 'unmirror.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 or later, BricsCAD (no ActiveX calls)'}, {'slug': 'asnap-round-line-coordinates-to-grid', 'title': 'AutoSnap (ASNAP)', 'desc': 'Rounds line and polyline vertices to the nearest multiple of a given step and draws cleaned copies on a separate Asnap layer, keeping the originals.', 'ar': 'يقرّب رؤوس الخطوط والخطوط المتعددة إلى أقرب مضاعف لخطوة محددة، ويرسم نسخًا منظّفة على طبقة منفصلة باسم Asnap مع الاحتفاظ بالعناصر الأصلية.', 'author': 'Li Jingkang (李靖康)', 'license': 'Apache-2.0', 'cat': 'cleanup-and-files', 'source': 'https://github.com/BossK73/AutoSnapLisp/tree/2159ebfb996d33cae3f85e2ae98f3b3c1aae0397', 'eplisp': 'https://eplisp.com/en/lisp/asnap-round-line-coordinates-to-grid/', 'cmds': 'ASNAP', 'files': 'AutoSnapPluginGB18030.lsp', 'req': 'AutoCAD (full version, not LT). The author tested it on AutoCAD 2018 and 2024 on Chinese (GB18030) Windows.'}, {'slug': 'cin-erase-objects-inside-polyline', 'title': 'Erase Objects Inside Polygon (CIN)', 'desc': 'Erases every object whose reference point (start, insertion or center point) lies inside a picked polyline boundary, without asking for confirmation.', 'ar': 'يمسح كل عنصر تقع نقطته المرجعية (نقطة البداية أو الإدراج أو المركز) داخل حدود خط متعدد مختار، دون طلب تأكيد.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'cleanup-and-files', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Utility%20Lisps/Erase%20Entities%20within%20Polyline', 'eplisp': 'https://eplisp.com/en/lisp/cin-erase-objects-inside-polyline/', 'cmds': 'CIN', 'files': 'CLRIN-bgol.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax); the repository says it also targets BricsCAD and ZWCAD.'}, {'slug': 'explodetotal-explode-all-blocks-bind-xrefs', 'title': 'Explode All Blocks and Bind Xrefs (EXPLODETOTAL)', 'desc': 'Binds all xrefs, unlocks every layer and explodes all blocks in the drawing, nested ones included, then purges; a safe mode keeps some blocks.', 'ar': 'يربط كل المراجع الخارجية (xrefs)، ويفك قفل كل الطبقات، ويفجّر كل البلوكات في الرسم بما فيها المتداخلة، ثم ينفّذ التنقية (purge)، مع وضع آمن يُبقي على بعض البلوكات.', 'author': 'Fauzan Alfi', 'license': 'MIT', 'cat': 'cleanup-and-files', 'source': 'https://github.com/fauzanalfi/cad-lsp-library/tree/385e7664b02bea6b5adaff7091689cc85fc16a52', 'eplisp': 'https://eplisp.com/en/lisp/explodetotal-explode-all-blocks-bind-xrefs/', 'cmds': 'EXPLODETOTAL, EXPLODETOTALSAFE', 'files': 'EXPLODETOTAL.lsp', 'req': 'AutoCAD (full version; not LT). Uses ActiveX methods to bind and explode; may also work in BricsCAD.'}, {'slug': 'flat-chz-getz-z-elevation-tools', 'title': 'Flatten / Set Z / Get Z (FLAT, CHZ, GETZ)', 'desc': 'Three small elevation commands: FLAT sets selected objects to Z=0, CHZ moves them to a typed elevation, and GETZ reports the Z or elevation of one object.', 'ar': 'ثلاثة أوامر صغيرة للمناسيب: يضع FLAT العناصر المحددة عند Z=0، وينقلها CHZ إلى منسوب يُكتب يدويًا، ويعرض GETZ قيمة Z أو منسوب عنصر واحد.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'cleanup-and-files', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/flat-chz-getz-z-elevation-tools/', 'cmds': 'CHZ, FLAT, GETZ', 'files': 'flatten.lsp, chz.lsp, getz.lsp', 'req': 'AutoCAD (including LT 2024 and later), BricsCAD and other CAD programs with AutoLISP. No Express Tools needed.'}, {'slug': 'lwp-erase-all-on-picked-layer', 'title': 'Delete Layer Contents (LWP)', 'desc': 'LWP erases every object on the layer of one picked object, in model space and all layouts, without asking for confirmation; the layer itself stays.', 'ar': 'يمسح الأمر LWP كل عنصر على طبقة عنصر واحد مُختار، في فضاء النموذج وجميع التخطيطات (Layouts)، دون طلب تأكيد؛ وتبقى الطبقة نفسها.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'cleanup-and-files', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858', 'eplisp': 'https://eplisp.com/en/lisp/lwp-erase-all-on-picked-layer/', 'cmds': 'LWP', 'files': 'LYRWIPE-bgol.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 or later, BricsCAD (no ActiveX calls)'}, {'slug': 'pa-audit-and-purge-all', 'title': 'Audit and Purge All (PA)', 'desc': 'Runs AUDIT with automatic fixing, then purges all unused named objects three times and removes unused registered applications, with no prompts.', 'ar': 'يشغّل أمر AUDIT مع الإصلاح التلقائي، ثم ينظّف (Purge) جميع العناصر المُسمّاة غير المستخدمة ثلاث مرات ويزيل التطبيقات المسجّلة غير المستخدمة، دون أي مطالبات.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'cleanup-and-files', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/pa-audit-and-purge-all/', 'cmds': 'PA', 'files': 'purgeall.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 and later, and other CAD programs whose -PURGE command takes the same options. Uses command calls only.'}, {'slug': 'atout-atin-attribute-export-import', 'title': 'Attribute Export-Import (ATOUT, ATIN)', 'desc': 'Exports block attributes to a CSV or tab-delimited file, optionally opened in Excel, and imports the edited values back into the same blocks by handle.', 'ar': 'يصدّر سمات البلوكات إلى ملف CSV أو ملف مفصول بعلامات جدولة، مع إمكانية فتحه في Excel، ثم يستورد القيم المعدّلة ويعيدها إلى البلوكات نفسها اعتمادًا على المعرّف (handle).', 'author': 'GitHubUser5376', 'license': 'Unlicense', 'cat': 'data-export', 'source': 'https://github.com/GitHubUser5376/AttributeImportExport/tree/8596a1a96281c0d7d249e8b8d47826a1af09c12b', 'eplisp': 'https://eplisp.com/en/lisp/atout-atin-attribute-export-import/', 'cmds': 'ATHELP, ATIN, ATIN-All, ATIN-Name, ATIN-Select, ATOUT, ATOUT-All, ATOUT-Name, ATOUT-Select, ATPort, ATPort-Release-Apps, ATPort-Release-Apps-Force, ATPort-Reset-Settings, ATPort-Set, ATPort-With', 'files': 'Attribute Export-Import.lsp', 'req': 'AutoCAD for Windows (full version; not LT); the code also refers to DraftSight. Microsoft Excel is needed only for the Excel option.'}, {'slug': 'ctexport-civil-point-tools', 'title': 'AutoLISP Civil Tools Community (CTCOORD, CTEXPORT, CTIMPORT, CTELEV, CTCHAINAGE, CTINTERP, CTPROFILE)', 'desc': 'A seven-command survey kit for POINT objects: coordinate and elevation labels, CSV export and import, chainage and offset, and elevation interpolation.', 'ar': 'مجموعة مساحية من سبعة أوامر لعناصر POINT: تسميات للإحداثيات والمناسيب، وتصدير واستيراد بصيغة CSV، وحساب المسافة التراكمية والإزاحة، واستيفاء المناسيب.', 'author': 'Truong Hoa and contributors', 'license': 'GPL-3.0-or-later', 'cat': 'data-export', 'source': 'https://github.com/ankaibua-spec/autolisp-civil-tools/tree/35498af60e7a267a41c14acbbcbefb07b1f21efa', 'eplisp': 'https://eplisp.com/en/lisp/ctexport-civil-point-tools/', 'cmds': 'CTCHAINAGE, CTCOORD, CTELEV, CTEXPORT, CTIMPORT, CTINTERP, CTPROFILE', 'files': 'act-load.lsp, act-core.lsp, act-coord.lsp, act-export.lsp, act-import.lsp, act-elev.lsp, act-chainage.lsp, act-interp.lsp, act-profile.lsp', 'req': 'AutoCAD or BricsCAD on Windows (full version; uses Visual LISP curve and ActiveX functions)'}, {'slug': 'dwg2dxf-batch-convert-folder', 'title': 'DWG2DXF', 'desc': 'DWG2DXF converts every DWG in a folder and its subfolders to ASCII DXF, binding external references first; the source DWG files are never saved.', 'ar': 'يحوّل الأمر DWG2DXF كل ملفات DWG في مجلد ومجلداته الفرعية إلى صيغة DXF نصية (ASCII)، مع ربط المراجع الخارجية أولًا، ودون حفظ ملفات DWG المصدر أبدًا.', 'author': 'FreudsCAT', 'license': 'MIT', 'cat': 'data-export', 'source': 'https://github.com/FreudsCAT/dwg2dxf/tree/ff2cfbcb25bbc88ef83e9ed7828ec14057cff30e', 'eplisp': 'https://eplisp.com/en/lisp/dwg2dxf-batch-convert-folder/', 'cmds': 'DWG2DXF, DXFCFG, DXFPATH, DXFRESET', 'files': 'DWG2DXF.lsp', 'req': 'AutoCAD, or AutoCAD LT 2024 or later, on Windows (no ActiveX)'}, {'slug': 'exportplotdata-parcels-to-csv', 'title': 'Export Plot Data (EXPORTPLOTDATA)', 'desc': 'EXPORTPLOTDATA matches parcel polylines with the number text inside each one and writes plot number, area and center X/Y to a CSV file.', 'ar': 'يطابق الأمر EXPORTPLOTDATA خطوط قطع الأراضي المتعددة مع نص الرقم داخل كل قطعة، ويكتب رقم القطعة ومساحتها وإحداثيَّي مركزها X/Y في ملف CSV.', 'author': 'Vijay (vjspab)', 'license': 'MIT', 'cat': 'data-export', 'source': 'https://github.com/vjspab/autocad-lisp-toolkit/tree/c244555256b43e9ad1e6b1f39a655aaf398ed129', 'eplisp': 'https://eplisp.com/en/lisp/exportplotdata-parcels-to-csv/', 'cmds': 'ExportPlotData', 'files': 'ExportPlotData_CORRECTED.lsp', 'req': 'AutoCAD (full version; uses ActiveX, so not AutoCAD LT), BricsCAD'}, {'slug': 'pcsv-polyline-vertices-to-csv', 'title': 'Export Polyline Coordinates (PCSV)', 'desc': 'PCSV writes every vertex of a selected polyline to a CSV file with point number, Easting, Northing and elevation columns, ready for Excel.', 'ar': 'يكتب الأمر PCSV كل رأس من رؤوس خط متعدد مُختار إلى ملف CSV بأعمدة لرقم النقطة والإحداثي الشرقي والإحداثي الشمالي والمنسوب، جاهزاً لبرنامج Excel.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'data-export', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858', 'eplisp': 'https://eplisp.com/en/lisp/pcsv-polyline-vertices-to-csv/', 'cmds': 'PCSV', 'files': 'PLCSVOUT-bgol.lsp', 'req': 'AutoCAD (full version; uses ActiveX, so not AutoCAD LT), BricsCAD'}, {'slug': 'ptim-import-xyz-points-as-text', 'title': 'Import Points (X,Y,Z,Remark) as Text', 'desc': 'PTIM reads a CSV/TXT file of X,Y,Z,Remark rows and places the remark as text at each 3D position, bringing survey points into a drawing fast.', 'ar': 'يقرأ الأمر PTIM ملف CSV/TXT يحتوي على صفوف X,Y,Z,Remark ويضع الملاحظة كنص عند كل موضع ثلاثي الأبعاد، مما يتيح إدخال النقاط المساحية إلى الرسم بسرعة.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'data-export', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Text%20Lisps/Import%20Point%20Data', 'eplisp': 'https://eplisp.com/en/lisp/ptim-import-xyz-points-as-text/', 'cmds': 'PTIM', 'files': 'PTIMPORT-bgol.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 or later, BricsCAD; does not use ActiveX.'}, {'slug': 'pxyz-export-text-points-to-csv', 'title': 'Export Text Points to CSV (PXYZ)', 'desc': 'Exports the X, Y, Z insertion coordinates and the content of selected TEXT objects to a CSV file, for example to list spot levels written as text.', 'ar': 'يُصدّر إحداثيات الإدراج X وY وZ ومحتوى كائنات TEXT المحددة إلى ملف CSV، وذلك مثلاً لحصر المناسيب النقطية المكتوبة كنص.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'data-export', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Text%20Lisps/Export%20Point%20Data', 'eplisp': 'https://eplisp.com/en/lisp/pxyz-export-text-points-to-csv/', 'cmds': 'PXYZ', 'files': 'PTXPORT-bgol.lsp', 'req': 'AutoCAD (full version; not LT), BricsCAD, ZWCAD. Uses Visual LISP ActiveX (vla/vlax) functions.'}, {'slug': 'texttocsv-text-table-to-csv', 'title': 'Text Table to CSV', 'desc': 'TEXTTOCSV turns a table drawn with loose TEXT and MTEXT objects into a CSV file, grouping rows by Y and columns by X; the file also has numbering commands.', 'ar': 'يحوّل الأمر TEXTTOCSV جدولاً مرسوماً بكائنات TEXT وMTEXT منفصلة إلى ملف CSV، مجمّعاً الصفوف حسب Y والأعمدة حسب X؛ ويحتوي الملف أيضاً على أوامر ترقيم.', 'author': 'ddddo', 'license': 'MIT', 'cat': 'data-export', 'source': 'https://github.com/ddddo86/AutoLSP/tree/d3c474625988ff2ce6a0c6c0b9e1d58ff8559b17', 'eplisp': 'https://eplisp.com/en/lisp/texttocsv-text-table-to-csv/', 'cmds': 'BLKNUM, INSERTINDEX, NUMCOPY, TEXTTOCSV', 'files': 'number.lsp', 'req': 'AutoCAD (versions that read UTF-8 LISP files), BricsCAD; TEXTTOCSV and NUMCOPY do not use ActiveX.'}, {'slug': 'vtab-polyline-vertex-coordinate-table', 'title': 'Polyline Coordinate Table (VTAB)', 'desc': 'Builds a text-based coordinate table (No., Easting, Northing and, for 3D polylines, Elevation) from the vertices of a selected polyline.', 'ar': 'يبني جدول إحداثيات نصياً (الرقم، والإحداثي الشرقي، والإحداثي الشمالي، وبالنسبة للخطوط المتعددة ثلاثية الأبعاد: المنسوب) من رؤوس خط متعدد محدد.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'data-export', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Polyline%20Lisps/Create%20Co-Ordinate%20Table', 'eplisp': 'https://eplisp.com/en/lisp/vtab-polyline-vertex-coordinate-table/', 'cmds': 'VTAB', 'files': 'VTXTABLE-bgol.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax); the repository says it also targets BricsCAD and ZWCAD.'}, {'slug': 'xtbl-csv-to-autocad-table', 'title': 'CSV to AutoCAD Table', 'desc': 'XTBL inserts a CSV file saved from Excel as a native AutoCAD TABLE object at a picked point, asking for the column width and the row height.', 'ar': 'يُدرج الأمر XTBL ملف CSV محفوظاً من Excel ككائن TABLE أصيل في AutoCAD عند نقطة يتم اختيارها، سائلاً عن عرض العمود وارتفاع الصف.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'data-export', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Utility%20Programs/Excel%20to%20CAD', 'eplisp': 'https://eplisp.com/en/lisp/xtbl-csv-to-autocad-table/', 'cmds': 'XTBL', 'files': 'CSVTABLE-bgol.lsp', 'req': 'AutoCAD 2005 or later (full version, not LT), BricsCAD; no Express Tools needed.'}, {'slug': 'msa7-mleader-smart-align', 'title': 'MLeaderSmartAlign (MSA7)', 'desc': 'Aligns selected multileaders along a line you drag with a live preview, ordering them to reduce crossing leader lines, with an optional perimeter layout.', 'ar': 'يحاذي القوائد المتعددة (Multileaders) المُختارة على امتداد خط تسحبه مع معاينة مباشرة، مرتّباً إياها لتقليل تقاطع خطوط القوائد، مع تخطيط محيطي اختياري.', 'author': 'Pavel Ivashin', 'license': 'MIT', 'cat': 'dimensions', 'source': 'https://github.com/ivashinpavel07/AutoCAD-AutoLISP-MLeaderSmartAlign/tree/0f317d658140a6274a4e333b412dfebf6b70c40a', 'eplisp': 'https://eplisp.com/en/lisp/msa7-mleader-smart-align/', 'cmds': 'MLEADERSMARTALIGN, MSA7', 'files': 'MLeaderSmartAlign_v07.lsp', 'req': 'AutoCAD for Windows (full version; not LT). Uses Visual LISP ActiveX and a grread live preview; untested in other CAD programs.'}, {'slug': 'plotdim-plot-dimensions-and-area', 'title': 'Plot Dimensions and Area Label', 'desc': "PLOTDIM puts aligned dimensions on all four sides of a rectangular plot and writes a readable 'Area: ... sq.m' label in the middle along the long side.", 'ar': "يضع الأمر PLOTDIM أبعاداً محاذية على الجوانب الأربعة لقطعة أرض مستطيلة، ويكتب تسمية مقروءة بصيغة 'Area: ... sq.m' في المنتصف على امتداد الجانب الطويل.", 'author': 'Vijay (vjspab)', 'license': 'MIT', 'cat': 'dimensions', 'source': 'https://github.com/vjspab/autocad-lisp-toolkit/tree/c244555256b43e9ad1e6b1f39a655aaf398ed129', 'eplisp': 'https://eplisp.com/en/lisp/plotdim-plot-dimensions-and-area/', 'cmds': 'PLOTDIM', 'files': 'PLOTDIM.lsp', 'req': 'AutoCAD (full version, not LT), BricsCAD; uses the DIMALIGNED, EXPLODE and JOIN commands.'}, {'slug': 'textoverride-dimension-text-override', 'title': 'Dimension Text Override (TEXTOVERRIDE)', 'desc': 'Sets or clears the text override of many dimensions at once, with short codes for common notes such as TYP, O.C. and THRU, or copies one over.', 'ar': 'يضبط أو يمسح تجاوز نص الأبعاد لعدد كبير من الأبعاد دفعة واحدة، مع رموز مختصرة لملاحظات شائعة مثل TYP وO.C. وTHRU، أو ينسخ تجاوزاً واحداً إلى غيره.', 'author': 'Matthew D. Jordan (jordanrobot)', 'license': 'MIT', 'cat': 'dimensions', 'source': 'https://github.com/jordanrobot/AutocadUtilities/tree/921e84680807dcb46a4c12dfa6f83a61e6774878', 'eplisp': 'https://eplisp.com/en/lisp/textoverride-dimension-text-override/', 'cmds': 'TEXTOVERRIDE', 'files': 'textOverride.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 and later, BricsCAD. Uses plain AutoLISP (entmod) only.'}, {'slug': 'cgrd-easting-northing-coordinate-grid', 'title': 'Coordinate Grid with E/N Labels (CGRD)', 'desc': 'Draws a coordinate grid over a picked area at a given spacing and labels the lines with "E" (Easting) values at the bottom and "N" (Northing) at left.', 'ar': 'يرسم شبكة إحداثيات فوق منطقة مختارة بتباعد محدد، ويضع على خطوطها تسميات بقيم «E» (الإحداثي الشرقي) في الأسفل و«N» (الإحداثي الشمالي) على اليسار.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'drawing-and-editing', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Land%20Survey%20Lisps/Draw%20Grid', 'eplisp': 'https://eplisp.com/en/lisp/cgrd-easting-northing-coordinate-grid/', 'cmds': 'CGRD', 'files': 'COORDGRID-bgol.lsp', 'req': 'AutoCAD (including LT 2024 and later), BricsCAD and other CAD programs with AutoLISP. No Express Tools needed.'}, {'slug': 'chm-chainage-marks-along-alignment', 'title': 'Mark Chainages Along Alignment', 'desc': 'CHM walks along a selected alignment at a fixed interval, drawing a perpendicular tick at each station and a chainage label with a set prefix and suffix.', 'ar': 'يسير الأمر CHM على طول محور محدد بمسافة ثابتة، ويرسم علامة عمودية عند كل محطة وتسمية للمسافة التراكمية (chainage) ببادئة ولاحقة محددتين.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'drawing-and-editing', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Alignment%20Lisps/Mark%20Chainages', 'eplisp': 'https://eplisp.com/en/lisp/chm-chainage-marks-along-alignment/', 'cmds': 'CHM', 'files': 'CHNMRK-bgol.lsp', 'req': 'AutoCAD (full version, not LT), BricsCAD; no Express Tools needed.'}, {'slug': 'pointsin-survey-points-importer', 'title': 'Survey Points Importer (POINTSIN)', 'desc': 'Reads a PNEZD/PENZD point file and places an attributed point block (number, description, elevation), a symbol block and a 3D point at each survey point.', 'ar': 'يقرأ ملف نقاط بصيغة PNEZD/PENZD ويضع عند كل نقطة مساحية بلوكاً بنقطة ذات خصائص (الرقم والوصف والمنسوب) وبلوك رمز ونقطة ثلاثية الأبعاد.', 'author': 'Thomas Gail Haws', 'license': 'GPL-3.0-or-later', 'cat': 'drawing-and-editing', 'source': 'https://github.com/hawstom/freeland/tree/0a64da566871f8e9eb3bbaf33490c0a73264ed89/Survey_Points_Importer', 'eplisp': 'https://eplisp.com/en/lisp/pointsin-survey-points-importer/', 'cmds': 'INSPT, POINTSIN', 'files': 'pointsin.lsp, point.dwg, TREE.dwg, SEWER-MANHOLE.dwg', 'req': 'AutoCAD (including LT 2024 and later), BricsCAD and other CAD programs with AutoLISP. No Express Tools needed.'}, {'slug': 'trimp-break-gap-at-crossing-line', 'title': 'Break Gap at Cutting Line (TRIMP)', 'desc': 'Breaks selected lines where they cross a picked cutting line, leaving an equal gap on both sides, so crossing lines can be shown as interrupted.', 'ar': 'يكسر الخطوط المحددة عند تقاطعها مع خط قطع يتم اختياره، تاركاً فجوة متساوية على الجانبين، حتى تظهر الخطوط المتقاطعة منقطعة.', 'author': 'Lance A. Endres', 'license': 'MIT', 'cat': 'drawing-and-editing', 'source': 'https://github.com/lendres/CAD-Support-Files/tree/b8303392c64a33077e883f51db54c00f3a710a5a/Support', 'eplisp': 'https://eplisp.com/en/lisp/trimp-break-gap-at-crossing-line/', 'cmds': 'TRIMP', 'files': 'trimp.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax), so it should also run in Visual LISP-compatible programs such as BricsCAD.'}, {'slug': 'tagdevices-fire-alarm-device-tags', 'title': 'Fire Alarm Device Tagger (TAGDEVICES)', 'desc': 'Writes tags such as L1/SD-1-GF under fire alarm device blocks, taking the device type from the block name and adding loop, running number and floor.', 'ar': 'يكتب علامات مثل L1/SD-1-GF أسفل بلوكات أجهزة إنذار الحريق، آخذاً نوع الجهاز من اسم البلوك ومضيفاً الحلقة والرقم التسلسلي والطابق.', 'author': 'hassin070', 'license': 'Apache-2.0', 'cat': 'electrical-design', 'source': 'https://github.com/hassin070/MEP-AUTOCAD-Scripts/tree/730be2e5f4d21e7b1ed4b678d989d52b0a61a1f5', 'eplisp': 'https://eplisp.com/en/lisp/tagdevices-fire-alarm-device-tags/', 'cmds': 'ResetTagCount, SetTagBase, SetTagCount, TagDevices', 'files': 'AutoDeviceTagger_Corrected.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax), so it should also run in Visual LISP-compatible programs such as BricsCAD.'}, {'slug': 'flatlay-move-to-one-layer-keep-appearance', 'title': 'FlattenLayer (FLATLAY)', 'desc': 'Moves selected objects to one layer and keeps their look by first writing ByLayer color, linetype, lineweight and transparency onto each object.', 'ar': 'ينقل العناصر المحددة إلى طبقة واحدة ويحافظ على مظهرها بأن يكتب أولًا على كل عنصر لونه ونوع خطه وسماكة خطه وشفافيته المأخوذة من الطبقة (ByLayer).', 'author': 'zenius (zxzenius)', 'license': 'MIT', 'cat': 'layer-tools', 'source': 'https://github.com/zxzenius/pnid_autolisps/tree/c4f757e52373a96320d4ed76b3ab20d954d6080e/FlattenLayer', 'eplisp': 'https://eplisp.com/en/lisp/flatlay-move-to-one-layer-keep-appearance/', 'cmds': 'flatlay', 'files': 'FlattenLayer.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax), so it should also run in Visual LISP-compatible programs such as BricsCAD.'}, {'slug': 'layaiacreateall-aia-ncs-layers', 'title': 'AG Layers AIA v5 (AIA/NCS standard layers)', 'desc': 'Creates or deletes about 1,450 US AIA/NCS v5 standard layers with colors, linetypes and descriptions, for every discipline or chosen discipline codes.', 'ar': 'ينشئ أو يحذف نحو 1450 طبقة قياسية أمريكية وفق معيار AIA/NCS v5 مع الألوان وأنواع الخطوط والأوصاف، لجميع التخصصات أو لرموز تخصصات مُختارة.', 'author': 'Arthur Ganem (LetsBIMtogether)', 'license': 'MIT', 'cat': 'layer-tools', 'source': 'https://github.com/LetsBIMtogether/AutoLisp/tree/7e3cb6c98e19043fed2c4865224fddf7b300a355', 'eplisp': 'https://eplisp.com/en/lisp/layaiacreateall-aia-ncs-layers/', 'cmds': 'LayAIAcreateAll, LayAIAcreateOnly, LayAIAdeleteAll, LayAIAdeleteOnly', 'files': 'AG_LayersAIA_v5.LSP', 'req': 'AutoCAD (full version; not LT) or BricsCAD. Uses ActiveX for layer descriptions and the -LINETYPE command to load linetypes.'}, {'slug': 'laycl-layer-color-legend', 'title': 'Layer Color Legend Generator', 'desc': 'LAYCL draws an alphabetical legend of every layer in the drawing: a line on each layer, followed by the layer name, its colour number and its description.', 'ar': 'يرسم الأمر LAYCL مفتاحاً (Legend) مرتّباً أبجدياً لجميع طبقات الرسم: خط على كل طبقة، يليه اسم الطبقة ورقم لونها ووصفها.', 'author': 'Arthur Ganem (LetsBIMtogether)', 'license': 'MIT', 'cat': 'layer-tools', 'source': 'https://github.com/LetsBIMtogether/AutoLisp/tree/7e3cb6c98e19043fed2c4865224fddf7b300a355', 'eplisp': 'https://eplisp.com/en/lisp/laycl-layer-color-legend/', 'cmds': 'LayCL', 'files': 'AG_LayerColorLegend_v4.LSP', 'req': 'AutoCAD (full version, not LT), BricsCAD; no Express Tools needed.'}, {'slug': 'ldel-delete-all-on-layer', 'title': 'Delete Everything on a Layer', 'desc': 'LDEL erases every object on the layer of a picked object after a Y/N confirmation; it refuses locked layers and keeps the layer itself.', 'ar': 'يمسح الأمر LDEL كل عنصر على طبقة عنصر مُختار بعد تأكيد بـ Y/N؛ ويرفض الطبقات المُقفلة ويُبقي على الطبقة نفسها.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'layer-tools', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/ldel-delete-all-on-layer/', 'cmds': 'LDEL', 'files': 'laydel.lsp', 'req': 'AutoCAD (full version, not LT), Civil 3D, BricsCAD.'}, {'slug': 'lo-lf-ll-layer-control-with-history', 'title': 'Layer Control (LO, OL, LF, FL, LL, LU)', 'desc': 'LO, LF and LL turn off, freeze or lock the layers of selected objects; OL, FL and LU reverse those changes step by step, latest set first.', 'ar': 'تقوم الأوامر LO وLF وLL بإطفاء طبقات العناصر المُختارة أو تجميدها أو قفلها؛ بينما تعكس الأوامر OL وFL وLU هذه التغييرات خطوة بخطوة، بدءاً بأحدث مجموعة.', 'author': 'jordanrobot (Matthew D. Jordan)', 'license': 'MIT', 'cat': 'layer-tools', 'source': 'https://github.com/jordanrobot/AutocadUtilities/tree/921e84680807dcb46a4c12dfa6f83a61e6774878', 'eplisp': 'https://eplisp.com/en/lisp/lo-lf-ll-layer-control-with-history/', 'cmds': 'fl, lf, ll, lo, lu, ol', 'files': 'layer-control.lsp', 'req': 'AutoCAD (full version; uses ActiveX for the regen), BricsCAD'}, {'slug': 'aru-area-in-six-units', 'title': 'Display Area in Units (ARU)', 'desc': "ARU reports a closed polyline's area in square meters, square inches, square feet, square yards, acres and hectares, and labels it in m².", 'ar': 'يعرض الأمر ARU مساحة خط متعدد مغلق بالمتر المربع والبوصة المربعة والقدم المربعة والياردة المربعة والأكر والهكتار، ويضع لها تسمية بوحدة m².', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858', 'eplisp': 'https://eplisp.com/en/lisp/aru-area-in-six-units/', 'cmds': 'ARU', 'files': 'AREAUNITS-bgol.lsp', 'req': 'AutoCAD (full version; uses ActiveX, so not AutoCAD LT), BricsCAD'}, {'slug': 'bdtbl-bd-bearing-distance-table', 'title': 'Bearings and Distances Table (BDTBL, BD)', 'desc': 'BDTBL lists each segment of a polyline with its surveyor bearing (N 12°34\'56" E) and length in a real AutoCAD table; BD labels a single line.', 'ar': 'يعرض الأمر BDTBL كل قطعة من الخط المتعدد مع اتجاهها المساحي (مثل N 12°34\'56" E) وطولها في جدول AutoCAD حقيقي، بينما يضع الأمر BD تسمية على خط واحد.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/bdtbl-bd-bearing-distance-table/', 'cmds': 'BD, BDTBL', 'files': 'bdtbl.lsp, bd.lsp, _utils.lsp', 'req': 'AutoCAD or Civil 3D (full version; BDTBL uses ActiveX and the TABLE object), BricsCAD'}, {'slug': 'elvd-interpolate-levels-between-texts', 'title': 'Interpolate Levels Between Two Texts (ELVD)', 'desc': 'Places linearly interpolated level texts at a fixed spacing along the straight line between two existing level texts picked in the drawing.', 'ar': 'يضع نصوص مناسيب مستوفاة خطيًا بتباعد ثابت على طول الخط المستقيم الواصل بين نصَّي منسوب موجودين يُختاران في الرسم.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Land%20Survey%20Lisps/Interpolate%20Elevation', 'eplisp': 'https://eplisp.com/en/lisp/elvd-interpolate-levels-between-texts/', 'cmds': 'ELVD', 'files': 'ELEVDIST-bgol.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 and later, BricsCAD, ZWCAD. Uses plain AutoLISP only.'}, {'slug': 'geotables-curve-line-point-tables', 'title': 'Curve, Line and Point Tables (GEOTABLES)', 'desc': 'Labels arcs, lines or their endpoints as C1, L1, P1 and builds curve, line and point tables with radius, length, bearing and coordinates.', 'ar': 'يسمّي الأقواس أو الخطوط أو نقاط نهاياتها بأسماء مثل C1 وL1 وP1، وينشئ جداول للمنحنيات والخطوط والنقاط تتضمن نصف القطر والطول والاتجاه والإحداثيات.', 'author': 'Thomas Gail Haws', 'license': 'GPL-3.0-or-later', 'cat': 'measuring-and-totals', 'source': 'https://github.com/hawstom/freeland/tree/0a64da566871f8e9eb3bbaf33490c0a73264ed89/Curve_etc_Tables_Auto', 'eplisp': 'https://eplisp.com/en/lisp/geotables-curve-line-point-tables/', 'cmds': 'CRVS-GT, CRVS-GTARCSLINES, CRVS-GTPOINTS, GEOTABLES, GT, GTA, GTP, GTT, GTTABLES', 'files': 'geotables.lsp, GeotablesLabel.dwg, GeotablesCHeader.dwg, GeotablesCTable.dwg, GeotablesLHeader.dwg, GeotablesLTable.dwg, GeotablesPHeader.dwg, GeotablesPTable.dwg', 'req': 'AutoCAD (full version) or compatible programs; no ActiveX, only AutoLISP and command calls. Needs the seven Geotables*.dwg block files.'}, {'slug': 'kl-count-and-total-length', 'title': 'KL - Count & Total Length', 'desc': 'KL lists the length of each selected line, polyline and spline on the command line and shows the object count and total length in an alert box.', 'ar': 'يعرض الأمر KL طول كل خط وخط متعدد ومنحنى Spline مُختار على سطر الأوامر، ويُظهر عدد العناصر والطول الإجمالي في مربع تنبيه.', 'author': 'Zaid Serieh (ZUS KILLER)', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/ZUS-KILLER/KL-LSP/tree/9d3f4a9c5c6eb0ec9d21f456798165cf4549d03f', 'eplisp': 'https://eplisp.com/en/lisp/kl-count-and-total-length/', 'cmds': 'KL', 'files': 'KL.LSP', 'req': 'AutoCAD, AutoCAD LT 2024 or later, BricsCAD (no ActiveX calls)'}, {'slug': 'labelacres-area-label-in-acres', 'title': 'Label Area in Acres (LABELACRES)', 'desc': 'Calculates the area of selected closed polylines, hatches, circles, ellipses and regions in acres and places a label like "2.3 AC" in the middle of each.', 'ar': 'يحسب مساحة الخطوط المتعددة المغلقة والتهشيرات والدوائر والقطوع الناقصة والمناطق (Regions) المُختارة بوحدة الأكر، ويضع تسمية مثل "2.3 AC" في منتصف كل منها.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/labelacres-area-label-in-acres/', 'cmds': 'LABELACRES', 'files': 'labelacres.lsp, _utils.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax), so it should also run in Visual LISP-compatible programs such as BricsCAD.'}, {'slug': 'maar-label-and-total-polygon-areas', 'title': 'Label and Total Polygon Areas (MAAR)', 'desc': 'Writes the area of each selected polyline as a text label inside it and prints the total area of all selected polylines on the command line.', 'ar': 'يكتب مساحة كل خط متعدد مُختار كتسمية نصية داخله، ويطبع المساحة الإجمالية لجميع الخطوط المتعددة المُختارة على سطر الأوامر.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Land%20Survey%20Lisps/Multiple%20Area', 'eplisp': 'https://eplisp.com/en/lisp/maar-label-and-total-polygon-areas/', 'cmds': 'MAAR', 'files': 'MULTIAREA-bgol.lsp', 'req': 'AutoCAD (full version; not LT), BricsCAD, ZWCAD. Uses Visual LISP ActiveX (vla/vlax) functions.'}, {'slug': 'mcarea-cadastral-area-label-at-centroid', 'title': 'Cadastral Area Label (MCAREA)', 'desc': "Calculates the area of a closed polyline and writes it as MTEXT at the polygon's true centroid, with an option that rounds coordinates to 2 decimals first.", 'ar': 'يحسب مساحة خط متعدد مغلق ويكتبها كنص MTEXT عند مركز ثقل المضلّع الحقيقي، مع خيار لتقريب الإحداثيات إلى منزلتين عشريتين أولاً.', 'author': 'Ronny García Guzmán', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/RonGrasz/Mensor-CAD/tree/fabff7af2fdbe361b6e707b918913b992f0ee21b/lisp', 'eplisp': 'https://eplisp.com/en/lisp/mcarea-cadastral-area-label-at-centroid/', 'cmds': 'MCAREA', 'files': 'MC-AREA.lsp', 'req': 'AutoCAD (full version, not LT) on Windows. Uses ActiveX and a DCL dialog; the area label is designed for m², so the drawing is expected to be in meters.'}, {'slug': 'mctable-coordinate-bearing-table', 'title': 'Coordinate and Bearing Table', 'desc': 'MCTABLE builds a vertex coordinate table and a bearing and distance table from a closed polyline, and marks each vertex with a circle and a number label.', 'ar': 'يبني الأمر MCTABLE جدول إحداثيات للرؤوس وجدولاً للاتجاهات (Bearings) والمسافات من خط متعدد مغلق، ويعلّم كل رأس بدائرة وتسمية رقمية.', 'author': 'Ronny García Guzmán', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/RonGrasz/Mensor-CAD/tree/fabff7af2fdbe361b6e707b918913b992f0ee21b/lisp', 'eplisp': 'https://eplisp.com/en/lisp/mctable-coordinate-bearing-table/', 'cmds': 'MCTABLE', 'files': 'MC-TABLE.lsp', 'req': 'AutoCAD for Windows (full version, not LT); uses a DCL dialog and TABLE objects. Not tested in BricsCAD.'}, {'slug': 'ne-zl-coordinate-elevation-labels', 'title': 'Northing/Easting and Elevation Labels (NE, ZL)', 'desc': 'Two labeling commands: NE writes northing and easting at picked points as two-line MText, and ZL writes the elevation of picked 3D points as text.', 'ar': 'أمران للتسمية: يكتب NE الإحداثيين الشمالي والشرقي عند نقاط مُختارة كنص MText بسطرين، ويكتب ZL منسوب النقاط ثلاثية الأبعاد المُختارة كنص.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/ne-zl-coordinate-elevation-labels/', 'cmds': 'NE, ZL', 'files': 'nelabel.lsp, zlabel.lsp, _utils.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 and later, Civil 3D, BricsCAD. Uses plain AutoLISP; needs _utils.lsp.'}, {'slug': 'pips-pipe-slope-from-invert-levels', 'title': 'Pipe Slope from Invert Levels', 'desc': 'PIPS takes two points and their invert levels, reports pipe length, fall and slope as 1:X, percent and degrees, warns on adverse grade and adds a label.', 'ar': 'يأخذ الأمر PIPS نقطتين ومنسوبي قاعيهما الداخليين (Invert Levels)، ويعرض طول الأنبوب والهبوط والميل بصيغ 1:X والنسبة المئوية والدرجات، ويحذّر من الميل العكسي ويضيف تسمية.', 'author': 'CivilTechSource (AutoCAD Lisps 4 All)', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/CivilTechSource/AutoCAD-Lisps-4-All/tree/ebf12c27ef9903c06f5f9a57ad369f74be211316/Drainage', 'eplisp': 'https://eplisp.com/en/lisp/pips-pipe-slope-from-invert-levels/', 'cmds': 'Pips', 'files': 'Pips - Calculate Pipe Slope v1.0.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 or later, BricsCAD; does not use ActiveX.'}, {'slug': 'plen-length-totals-by-layer', 'title': 'Length Totals by Layer (PLEN)', 'desc': 'Totals the lengths of selected lines and polylines layer by layer and writes the per-layer sums and a grand total as text in the drawing.', 'ar': 'يجمع أطوال الخطوط والخطوط المتعددة المُختارة طبقةً طبقة، ويكتب مجاميع كل طبقة والمجموع الكلي كنص في الرسم.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Polyline%20Lisps/Calculate%20Length', 'eplisp': 'https://eplisp.com/en/lisp/plen-length-totals-by-layer/', 'cmds': 'PLEN', 'files': 'PLLENTAB-bgol.lsp', 'req': 'AutoCAD (full version; not LT), BricsCAD, ZWCAD. Uses Visual LISP ActiveX (vla/vlax) functions.'}, {'slug': 'slp-slope-label-between-points', 'title': 'Slope Between Two Points', 'desc': 'SLP computes the slope between two picked 3D points from their elevation difference over horizontal distance and labels it at the midpoint.', 'ar': 'يحسب الأمر SLP الميل بين نقطتين ثلاثيتي الأبعاد يتم اختيارهما من فرق المنسوب بينهما مقسوماً على المسافة الأفقية، ويضع التسمية عند نقطة المنتصف.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/slp-slope-label-between-points/', 'cmds': 'SLP', 'files': 'slope.lsp, _utils.lsp', 'req': 'AutoCAD (full version, not LT), Civil 3D, BricsCAD.'}, {'slug': 'tarea-area-label-square-metres', 'title': 'Area Label in Square Metres (TAREA)', 'desc': 'Labels the area of picked closed polylines in square metres, converted from the drawing units, with a live preview of the label before placing it.', 'ar': 'يضع تسمية لمساحة الخطوط المتعددة المغلقة المختارة بالمتر المربع، بعد تحويلها من وحدات الرسم، مع معاينة حية للتسمية قبل وضعها.', 'author': 'ddddo', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/ddddo86/AutoLSP/tree/d3c474625988ff2ce6a0c6c0b9e1d58ff8559b17', 'eplisp': 'https://eplisp.com/en/lisp/tarea-area-label-square-metres/', 'cmds': 'TAREA', 'files': 'TArea.lsp', 'req': 'AutoCAD (full version; not LT). Uses ActiveX and grread; likely to work in BricsCAD as well.'}, {'slug': 'tlen-total-length-of-curves', 'title': 'Total Length (TLEN)', 'desc': 'Adds up the true length of selected lines, polylines, arcs, circles, ellipses and splines, and prints the total in drawing units and in miles.', 'ar': 'يجمع الطول الحقيقي للخطوط والخطوط المتعددة والأقواس والدوائر والقطوع الناقصة والمنحنيات الحرة المحددة، ويطبع المجموع بوحدات الرسم وبالميل.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/tlen-total-length-of-curves/', 'cmds': 'TLEN', 'files': 'totallength.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax), so it should also run in Visual LISP-compatible programs such as BricsCAD.'}, {'slug': 'totalarea-sum-closed-areas', 'title': 'Total Area', 'desc': 'TOTALAREA adds up the areas of selected closed polylines, hatches, circles, ellipses and regions and reports the count and total at the command line.', 'ar': 'يجمع الأمر TOTALAREA مساحات الخطوط المتعددة المغلقة والتهشيرات والدوائر والقطوع الناقصة والمناطق المحددة، ويعرض العدد والمجموع في سطر الأوامر.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'measuring-and-totals', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/totalarea-sum-closed-areas/', 'cmds': 'TOTALAREA', 'files': 'totalarea.lsp', 'req': 'AutoCAD (full version, not LT), Civil 3D, BricsCAD.'}, {'slug': 'bak-timestamped-drawing-backup', 'title': 'Timestamped Backup Copy', 'desc': 'BAK writes a date- and time-stamped copy of the saved DWG file into a bak subfolder next to the drawing, giving you quick manual version backups.', 'ar': 'يكتب الأمر BAK نسخة من ملف DWG المحفوظ مختومة بالتاريخ والوقت داخل مجلد فرعي باسم bak بجوار ملف الرسم، ليمنحك نسخًا احتياطية سريعة للإصدارات يدويًا.', 'author': 'Jacob Dein', 'license': 'MIT', 'cat': 'other', 'source': 'https://github.com/jacobdein/AutoLISP/tree/fd33423435da329d393b8d8552d3e69d03f94930', 'eplisp': 'https://eplisp.com/en/lisp/bak-timestamped-drawing-backup/', 'cmds': 'BAK', 'files': 'bak.lsp', 'req': 'AutoCAD for Windows, BricsCAD for Windows; uses Visual LISP file functions.'}, {'slug': 't2z-point-z-from-nearest-text', 'title': 'Point Z from Nearest Text (T2Z)', 'desc': 'Sets the Z value of selected points or blocks to the number in the nearest text and adds a small check label that shows each new elevation.', 'ar': 'يضبط قيمة Z للنقاط أو البلوكات المحددة على الرقم الموجود في أقرب نص، ويضيف تسمية تحقق صغيرة تُظهر كل منسوب جديد.', 'author': 'CivilTechSource (AutoCAD Lisps 4 All)', 'license': 'MIT', 'cat': 'other', 'source': 'https://github.com/CivilTechSource/AutoCAD-Lisps-4-All/tree/ebf12c27ef9903c06f5f9a57ad369f74be211316/Survey', 'eplisp': 'https://eplisp.com/en/lisp/t2z-point-z-from-nearest-text/', 'cmds': 'T2Z', 'files': 'T2Z - Point to Nearest Text Elevation.lsp', 'req': 'AutoCAD for Windows (full version; not LT). Uses ActiveX and Windows Script Host for the confirmation dialog.'}, {'slug': 'turn-vehicle-turning-path-tracker', 'title': 'Turning Path Tracker (TURN)', 'desc': 'TURN is a free swept-path tool: it follows a polyline course with a vehicle and draws tire paths, body outlines at intervals and the swept envelope.', 'ar': 'الأمر TURN أداة مجانية لمسار الكنس: يتبع مساراً على خط متعدد بمركبة ويرسم مسارات الإطارات وحدود جسم المركبة على فترات والغلاف المكنوس.', 'author': 'Thomas Gail Haws', 'license': 'GPL-3.0-or-later', 'cat': 'other', 'source': 'https://github.com/hawstom/freeland/tree/0a64da566871f8e9eb3bbaf33490c0a73264ed89', 'eplisp': 'https://eplisp.com/en/lisp/turn-vehicle-turning-path-tracker/', 'cmds': 'buildvehicle, buildvehicle-new, bv, drive, turn', 'files': 'turn.lsp, turn-vehicles.dat, turn-layers.dat', 'req': 'AutoCAD (full version; uses Visual LISP curve functions and the UNION/PEDIT commands). Likely to work in BricsCAD, not verified.'}, {'slug': 'batchplot-rectangles-to-pdfs', 'title': 'BATCHPLOT', 'desc': 'BATCHPLOT plots every rectangle on the batchplot layer in model space to its own A3 PDF, saving the files numbered in a new folder.', 'ar': 'يطبع الأمر BATCHPLOT كل مستطيل موجود على طبقة batchplot في فضاء النموذج إلى ملف PDF مستقل بمقاس A3، ويحفظ الملفات مرقّمة في مجلد جديد.', 'author': 'Piotr Iwanicki', 'license': 'GPL-3.0', 'cat': 'plotting', 'source': 'https://github.com/PI-Prot-On/batchplot-autolisp/tree/3a12d753c5037e466a4671855c9f6a3548e14dfa', 'eplisp': 'https://eplisp.com/en/lisp/batchplot-rectangles-to-pdfs/', 'cmds': 'batchplot', 'files': 'batchplot.lsp', 'req': 'AutoCAD (full version; uses ActiveX and English -PLOT options). May fail on localized versions.'}, {'slug': 'plt-publish-all-layouts-to-pdf', 'title': 'Plot All Layouts to PDF (PLT)', 'desc': 'PLT publishes every paper-space layout in the drawing, sorted by name, to one multi-page PDF saved next to the DWG under the same name.', 'ar': 'ينشر الأمر PLT جميع تخطيطات فضاء الورقة في الرسم، مرتّبة حسب الاسم، إلى ملف PDF واحد متعدد الصفحات يُحفظ بجانب ملف DWG وبالاسم نفسه.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'plotting', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/plt-publish-all-layouts-to-pdf/', 'cmds': 'PLT', 'files': 'plot.lsp', 'req': 'AutoCAD (full version; uses ActiveX and -PUBLISH). PUBLISH may behave differently in BricsCAD.'}, {'slug': 'updatelayouts-rename-layouts-from-title-block', 'title': 'Rename Layouts from Title Block Attributes', 'desc': 'UPDATELAYOUTS renames each layout tab to the sheet number and title read from attributes of the title block placed on that layout, for one or all layouts.', 'ar': 'يعيد الأمر UPDATELAYOUTS تسمية كل علامة تبويب تخطيط برقم اللوحة وعنوانها المقروءين من خصائص بلوك العنوان الموضوع على ذلك التخطيط، لتخطيط واحد أو لجميع التخطيطات.', 'author': 'Tommy Lee', 'license': 'MIT', 'cat': 'plotting', 'source': 'https://github.com/tommylee0923/autocad-update-layout-name/tree/1643ea74d986a4f0e15c75256d785d9030139661/src', 'eplisp': 'https://eplisp.com/en/lisp/updatelayouts-rename-layouts-from-title-block/', 'cmds': 'UpdateLayouts', 'files': 'UpdateLayouts.lsp', 'req': 'AutoCAD (full version, not LT), BricsCAD; no Express Tools needed.'}, {'slug': 'dbof-double-sided-polyline-offset', 'title': 'Double-Sided Polyline Offset', 'desc': 'DBOF offsets selected polylines to both sides in one pass, with separate right and left distances, so road edges come straight from centerlines.', 'ar': 'يزيح الأمر DBOF الخطوط المتعددة المحددة إلى الجانبين في مرة واحدة، بمسافتين منفصلتين لليمين واليسار، بحيث تُستخرج حواف الطرق مباشرة من محاورها الوسطى.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'polyline-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Polyline%20Lisps/Offset%20Polyline%20on%20either%20Side', 'eplisp': 'https://eplisp.com/en/lisp/dbof-double-sided-polyline-offset/', 'cmds': 'DBOF', 'files': 'DBLOFST-bgol.lsp', 'req': 'AutoCAD (full version, not LT), BricsCAD; no Express Tools needed.'}, {'slug': 'gapc-find-open-polylines', 'title': 'Find Open Polylines', 'desc': 'GAPC finds selected polylines that are not flagged as closed and marks each start point with a circle, a quick check before area takes or hatching.', 'ar': 'يعثر الأمر GAPC على الخطوط المتعددة المحددة غير المعلّمة كمغلقة، ويضع علامة دائرية عند نقطة بداية كل منها، في فحص سريع قبل حساب المساحات أو التظليل.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'polyline-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Polyline%20Lisps/Find%20Open%20Polygon', 'eplisp': 'https://eplisp.com/en/lisp/gapc-find-open-polylines/', 'cmds': 'GAPC', 'files': 'GAPCHECK-bgol.lsp', 'req': 'AutoCAD (full version, not LT), BricsCAD; no Express Tools needed.'}, {'slug': 'lineshell-offset-close-hatch', 'title': 'LineShell', 'desc': 'LINESHELL offsets centerlines to both sides, closes the ends, joins them into a closed polyline, can hatch it and can make a block of the result.', 'ar': 'يقوم الأمر LINESHELL بإزاحة (Offset) الخطوط المركزية إلى الجانبين، وإغلاق النهايات، ودمجها في خط متعدد مغلق، ويمكنه تهشيره وتحويل النتيجة إلى بلوك.', 'author': 'Franklin Rodriguez', 'license': 'GPL-3.0', 'cat': 'polyline-tools', 'source': 'https://github.com/cyberec20/LineShell_Lsp/tree/d48a37955972e32974147295a5f01db68c042034', 'eplisp': 'https://eplisp.com/en/lisp/lineshell-offset-close-hatch/', 'cmds': 'LineShell', 'files': 'LineShell.lsp', 'req': 'AutoCAD (full version, not LT); uses ActiveX plus the PEDIT and -BLOCK commands.'}, {'slug': 'mcsubdiv-parcel-subdivision-by-area', 'title': 'Parcel Subdivision by Area (MCSUBDIV)', 'desc': 'Splits a closed straight-sided parcel into equal-area lots, or into a lot of a given area or percentage plus the rest, using parallel or fan cuts.', 'ar': 'يقسّم قطعة أرض مغلقة مستقيمة الأضلاع إلى قطع متساوية المساحة، أو إلى قطعة بمساحة أو نسبة مئوية معيّنة مع الباقي، باستخدام تقطيعات متوازية أو مروحية.', 'author': 'Ronny García Guzmán', 'license': 'MIT', 'cat': 'polyline-tools', 'source': 'https://github.com/RonGrasz/Mensor-CAD/tree/fabff7af2fdbe361b6e707b918913b992f0ee21b/lisp', 'eplisp': 'https://eplisp.com/en/lisp/mcsubdiv-parcel-subdivision-by-area/', 'cmds': 'MCSUBDIV', 'files': 'MC-SUBDIV.lsp', 'req': 'AutoCAD for Windows (full version; not LT). Uses Visual LISP ActiveX and a DCL dialog.'}, {'slug': 'ctextall-copy-text-to-many', 'title': 'Copy Text to Many', 'desc': 'CTEXTALL applies one string, typed or copied from a source object, to many TEXT, MTEXT, attribute, dimension and multileader objects picked one by one.', 'ar': 'يطبّق الأمر CTEXTALL نصًا واحدًا، مكتوبًا أو منسوخًا من عنصر مصدر، على عناصر كثيرة من نوع TEXT وMTEXT وسمات وأبعاد وخطوط إرشادية متعددة تُختار واحدًا تلو الآخر.', 'author': 'Fauzan Alfi', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/fauzanalfi/cad-lsp-library/tree/385e7664b02bea6b5adaff7091689cc85fc16a52', 'eplisp': 'https://eplisp.com/en/lisp/ctextall-copy-text-to-many/', 'cmds': 'CTEXTALL', 'files': 'CTEXTALL.lsp', 'req': 'AutoCAD (full version, not LT), BricsCAD; no Express Tools needed.'}, {'slug': 'cth-scaletxt-text-height', 'title': 'Change / Scale Text Height (CTH, SCALETXT)', 'desc': "CTH gives all selected texts one fixed height, while SCALETXT multiplies each text's current height by a factor; the texts do not move.", 'ar': 'يمنح الأمر CTH كل النصوص المحددة ارتفاعًا ثابتًا واحدًا، بينما يضرب الأمر SCALETXT ارتفاع كل نص الحالي في معامل محدد، دون أن تتحرك النصوص من مواضعها.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/cth-scaletxt-text-height/', 'cmds': 'CTH, SCALETXT', 'files': 'chtxth.lsp, scaletxt.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 or later, BricsCAD (no ActiveX calls)'}, {'slug': 'm2tx-mtext-to-single-line-text', 'title': 'MText to Single-Line Text (M2TX)', 'desc': 'Turns each selected MText into one single-line TEXT, joining its paragraphs into a single line, and deletes the original MText objects.', 'ar': 'يحوّل كل عنصر MText مُختار إلى عنصر TEXT واحد بسطر واحد، بدمج فقراته في سطر واحد، ويحذف عناصر MText الأصلية.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Text%20Lisps/Convert%20MText%20to%20Text%20in%20CAD', 'eplisp': 'https://eplisp.com/en/lisp/m2tx-mtext-to-single-line-text/', 'cmds': 'M2TX', 'files': 'MT2TX-bgol.lsp', 'req': 'AutoCAD (full version; not LT), BricsCAD, ZWCAD. Uses Visual LISP ActiveX (vla/vlax) functions.'}, {'slug': 'nscl-math-on-numeric-text', 'title': 'Batch Numeric Text Calculator (NSCL)', 'desc': 'NSCL multiplies, divides, adds to or subtracts from the value of selected numeric texts and writes the result back in place with 4 decimals.', 'ar': 'يقوم الأمر NSCL بضرب قيم النصوص الرقمية المُختارة أو قسمتها أو الإضافة إليها أو الطرح منها، ويكتب النتيجة مكانها بأربع منازل عشرية.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858', 'eplisp': 'https://eplisp.com/en/lisp/nscl-math-on-numeric-text/', 'cmds': 'NSCL', 'files': 'NUMSC-bgol.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 or later, BricsCAD (no ActiveX calls)'}, {'slug': 'ny-circled-sequential-numbers', 'title': 'Sıralı Numara (NY)', 'desc': 'NY draws a circle with the next sequential number centered inside at each point you click; start number, increment and circle radius are adjustable.', 'ar': 'يرسم الأمر NY دائرة بداخلها الرقم التسلسلي التالي متمركزاً عند كل نقطة تنقر عليها؛ ويمكن ضبط رقم البداية ومقدار الزيادة ونصف قطر الدائرة.', 'author': 'Mesut Akcan', 'license': 'GPL-3.0', 'cat': 'text-tools', 'source': 'https://github.com/mesutakcan/numbering-autolisp/tree/7c39b9321754fc2ca61c3995ac78401370ffdadd', 'eplisp': 'https://eplisp.com/en/lisp/ny-circled-sequential-numbers/', 'cmds': 'NY', 'files': 'numbering.lsp', 'req': 'AutoCAD (full version; uses ActiveX for the undo mark), BricsCAD'}, {'slug': 'pdec-text-decimal-places', 'title': 'Set Decimal Places of Numeric Text', 'desc': 'PDEC rewrites the value of selected numeric TEXT objects to a fixed 1 to 4 decimal places, giving elevation and coordinate labels one consistent format.', 'ar': 'يعيد الأمر PDEC كتابة قيم عناصر TEXT الرقمية المُختارة بعدد ثابت من المنازل العشرية من 1 إلى 4، لتوحيد تنسيق تسميات المناسيب والإحداثيات.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Text%20Lisps/Change%20Precision', 'eplisp': 'https://eplisp.com/en/lisp/pdec-text-decimal-places/', 'cmds': 'PDEC', 'files': 'PREC-bgol.lsp', 'req': 'AutoCAD (full version, not LT), BricsCAD; no Express Tools needed.'}, {'slug': 'plotnum-number-plots-along-guide-line', 'title': 'Plot Numbering Along a Guide Line (PLOTNUM)', 'desc': 'Numbers closed plot or room polygons with prefixed labels such as L01, L02 in the order a hand-drawn open guide polyline passes through them.', 'ar': 'يرقّم مضلّعات قطع الأراضي أو الغرف المغلقة بتسميات ذات بادئة مثل L01 وL02، بالترتيب الذي يمرّ به خط متعدد إرشادي مفتوح مرسوم يدوياً عبرها.', 'author': 'Vijay (vjspab)', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/vjspab/autocad-lisp-toolkit/tree/c244555256b43e9ad1e6b1f39a655aaf398ed129', 'eplisp': 'https://eplisp.com/en/lisp/plotnum-number-plots-along-guide-line/', 'cmds': 'PlotNum', 'files': 'PlotNumbering.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax), so it should also run in Visual LISP-compatible programs such as BricsCAD.'}, {'slug': 'psfx-text-prefix-suffix', 'title': 'Append Prefix, Suffix (PSFX)', 'desc': 'PSFX adds the same prefix and/or suffix to every selected single-line text in one pass, handy for labeling levels or adding units to values.', 'ar': 'يضيف الأمر PSFX البادئة و/أو اللاحقة نفسها إلى كل نص أحادي السطر محدد في مرة واحدة، وهو مفيد لترقيم المناسيب أو إضافة الوحدات إلى القيم.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858', 'eplisp': 'https://eplisp.com/en/lisp/psfx-text-prefix-suffix/', 'cmds': 'PSFX', 'files': 'PSAP-bgol.lsp', 'req': 'AutoCAD (full version; uses ActiveX, so not AutoCAD LT), BricsCAD'}, {'slug': 'rndv-round-numeric-text-to-increment', 'title': 'Round Numeric Text (RNDV)', 'desc': 'Rounds the value of selected numeric TEXT objects to the nearest multiple of a step such as 0.005 and writes the result back with three decimals.', 'ar': 'يقرّب قيمة كائنات TEXT الرقمية المحددة إلى أقرب مضاعف لخطوة مثل 0.005، ثم يعيد كتابة النتيجة بثلاث خانات عشرية.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Text%20Lisps/Round%20off%20Values', 'eplisp': 'https://eplisp.com/en/lisp/rndv-round-numeric-text-to-increment/', 'cmds': 'RNDV', 'files': 'RNDVAL-bgol.lsp', 'req': 'AutoCAD (including LT 2024 and later), BricsCAD and other CAD programs with AutoLISP. No Express Tools needed.'}, {'slug': 'sltc-select-text-by-pattern', 'title': 'Select Text by Pattern (SLTC)', 'desc': 'Finds every single-line TEXT whose content starts with, ends with or contains a given string and leaves the matches selected for editing.', 'ar': 'يجد كل كائن TEXT أحادي السطر يبدأ محتواه بسلسلة معينة أو ينتهي بها أو يحتوي عليها، ويترك النتائج المطابقة محددة للتحرير.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Text%20Lisps/Select%20Texts%20Containing', 'eplisp': 'https://eplisp.com/en/lisp/sltc-select-text-by-pattern/', 'cmds': 'SLTC', 'files': 'TXTFIND-bgol.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 and later, BricsCAD, ZWCAD. Uses plain AutoLISP only.'}, {'slug': 'snck-missing-duplicate-number-check', 'title': 'Find Missing/Duplicate Numbers (SNCK)', 'desc': 'Scans selected number labels, lists the numbers missing between the lowest and highest value and those used twice, and marks the repeated labels.', 'ar': 'يفحص تسميات الأرقام المحددة، ويعرض الأرقام المفقودة بين أدنى قيمة وأعلى قيمة والأرقام المستخدمة مرتين، ويعلّم التسميات المكررة.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858/Text%20Lisps/Check%20Missing%20Numbers%20in%20Sequence', 'eplisp': 'https://eplisp.com/en/lisp/snck-missing-duplicate-number-check/', 'cmds': 'SNCK', 'files': 'SEQCHK-bgol.lsp', 'req': 'AutoCAD (full version, not LT). Uses ActiveX (vla/vlax); the repository says it also targets BricsCAD and ZWCAD.'}, {'slug': 't2m-text-to-mtext', 'title': 'TEXT to MTEXT', 'desc': 'T2M converts each selected single-line TEXT into its own MTEXT with the same string, height, style and rotation, then deletes the original TEXT.', 'ar': 'يحوّل الأمر T2M كل كائن TEXT أحادي السطر محدد إلى كائن MTEXT مستقل بنفس السلسلة والارتفاع والنمط والدوران، ثم يحذف كائن TEXT الأصلي.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/t2m-text-to-mtext/', 'cmds': 'T2M', 'files': 'txt2mtxt.lsp', 'req': 'AutoCAD (full version, not LT), Civil 3D, BricsCAD.'}, {'slug': 'tfrm-box-around-text', 'title': 'Box around a Text (TFRM)', 'desc': "TFRM draws a closed rectangular polyline around each selected TEXT or MTEXT, sized to that text's own extents plus a small margin.", 'ar': 'يرسم الأمر TFRM خطاً متعدداً مستطيلاً مغلقاً حول كل كائن TEXT أو MTEXT محدد، بحجم يناسب حدود ذلك النص مع هامش صغير.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858', 'eplisp': 'https://eplisp.com/en/lisp/tfrm-box-around-text/', 'cmds': 'TFRM', 'files': 'TXTFR-bgol.lsp', 'req': 'AutoCAD (full version; uses ActiveX, so not AutoCAD LT), BricsCAD'}, {'slug': 'titlecase-makeupper-makelower-text-case', 'title': 'Text Case Tools (TITLECASE, MAKEUPPER, MAKELOWER)', 'desc': 'Three commands that change selected text to Title Case, UPPERCASE or lowercase while keeping MText formatting codes such as fonts and line breaks.', 'ar': 'ثلاثة أوامر تغيّر النص المحدد إلى حالة العنوان Title Case أو الأحرف الكبيرة UPPERCASE أو الأحرف الصغيرة lowercase، مع الحفاظ على رموز تنسيق MText مثل الخطوط وفواصل الأسطر.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/titlecase-makeupper-makelower-text-case/', 'cmds': 'MAKELOWER, MAKEUPPER, TITLECASE', 'files': 'titlecase.lsp, makeupper.lsp, makelower.lsp, _utils.lsp', 'req': 'AutoCAD (full version; not LT), Civil 3D; should also work in BricsCAD, which supports ActiveX.'}, {'slug': 'trot-flip-upside-down-text', 'title': 'Make Text Right-Side Up (TROT)', 'desc': 'Finds upside-down TEXT, MTEXT and ATTDEF objects (rotation between 90° and 270°) in a selection and turns them 180° so they read left to right.', 'ar': 'يجد كائنات TEXT وMTEXT وATTDEF المقلوبة (دورانها بين 90° و270°) داخل تحديد ما، ويديرها 180° لتُقرأ من اليسار إلى اليمين.', 'author': 'Michael Flynn', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/mf4633/C3D-AutoCAD/tree/eeeda7b7b3ffe98917d4b2b3d329d6b84a966035', 'eplisp': 'https://eplisp.com/en/lisp/trot-flip-upside-down-text/', 'cmds': 'TROT', 'files': 'trot.lsp', 'req': 'AutoCAD (including LT 2024 and later), BricsCAD and other CAD programs with AutoLISP. No Express Tools needed.'}, {'slug': 'txsw-swap-two-texts', 'title': 'Interchange Texts (TXSW)', 'desc': 'TXSW exchanges the content of two picked TEXT or MTEXT objects while their position, height, layer and rotation stay exactly as they were.', 'ar': 'يتبادل الأمر TXSW محتوى كائنين TEXT أو MTEXT يتم اختيارهما، بينما يبقى موضعهما وارتفاعهما وطبقتهما ودورانهما كما هي تماماً.', 'author': 'BGol Community', 'license': 'MIT', 'cat': 'text-tools', 'source': 'https://github.com/thevijayparmar/bgol-cad-lisps/tree/3acbe32f71b489f4c81dcd9372f989591a9be858', 'eplisp': 'https://eplisp.com/en/lisp/txsw-swap-two-texts/', 'cmds': 'TXSW', 'files': 'TXTSWAP-bgol.lsp', 'req': 'AutoCAD, AutoCAD LT 2024 or later, BricsCAD (no ActiveX calls)'}]

# ---- Community Library: third-party open-source tools (NOT CAD Lisp originals) ----
# Redistributed unchanged under each author's open license, with attribution.
# Source data verified at author repos; see eplisp/open-licensed-report.md.
LIB_CATS = {
 "block-tools": ("Block Tools", "أدوات البلوكات"),
 "cleanup-and-files": ("Cleanup & Files", "التنظيف والملفات"),
 "data-export": ("Data Export", "تصدير البيانات"),
 "dimensions": ("Dimensions", "الأبعاد"),
 "drawing-and-editing": ("Drawing & Editing", "الرسم والتحرير"),
 "electrical-design": ("Electrical Design", "التصميم الكهربائي"),
 "layer-tools": ("Layer Tools", "أدوات الطبقات"),
 "measuring-and-totals": ("Measuring & Totals", "القياس والمجاميع"),
 "other": ("Other Tools", "أدوات أخرى"),
 "plotting": ("Plotting", "الطباعة"),
 "polyline-tools": ("Polyline Tools", "أدوات الخطوط المتعددة"),
 "text-tools": ("Text Tools", "أدوات النصوص"),
}
LIB_ICONS = {"block-tools": "blocks", "cleanup-and-files": "toolbox", "data-export": "calc",
 "dimensions": "dim", "drawing-and-editing": "pencil", "electrical-design": "beam",
 "layer-tools": "layers", "measuring-and-totals": "ruler", "other": "toolbox",
 "plotting": "plan", "polyline-tools": "pencil", "text-tools": "text"}
LICENSE_URLS = {
 "MIT": "https://opensource.org/licenses/MIT",
 "Apache-2.0": "https://www.apache.org/licenses/LICENSE-2.0",
 "GPL-2.0-only": "https://www.gnu.org/licenses/old-licenses/gpl-2.0.html",
 "GPL-3.0": "https://www.gnu.org/licenses/gpl-3.0.html",
 "GPL-3.0-or-later": "https://www.gnu.org/licenses/gpl-3.0.html",
 "Unlicense": "https://unlicense.org/",
}

def lib_card(tool, lang):
    t = UI[lang]; pre = prefix(lang); ar = lang == "ar"
    desc = tool["ar"] if ar else tool["desc"]
    cat = LIB_CATS[tool["cat"]][1 if ar else 0]
    cmds = tool["cmds"].split(", ")
    cmd_html = "".join(f'<span class="cmd">{esc(c)}</span> ' for c in cmds[:3])
    if len(cmds) > 3:
        cmd_html += f'<span class="cmd">+{len(cmds)-3}</span>'
    return f"""<div class="card" data-card="{tool['cat']}">
<div class="cover"><img src="/assets/covers/lib-{tool['cat']}.svg" alt="{esc(cat)}" loading="lazy" width="800" height="800"></div>
<div class="row"><span class="badge cat">{esc(cat)}</span><span class="badge free">{esc(tool['license'])}</span></div>
<h3><a href="{pre}/library/{tool['slug']}/">{esc(tool['title'])}</a></h3>
<p>{esc(desc)}</p>
<p class="meta">{'المؤلف' if ar else 'By'}: {esc(tool['author'])}<br>{cmd_html}</p>
<div class="row"><span class="price free">{t['free']}</span><a class="btn blue small" href="{pre}/library/{tool['slug']}/">{t['download']}</a></div>
</div>"""

def build_library(lang):
    t = UI[lang]; pre = prefix(lang); ar = lang == "ar"
    n = len(LIBRARY)
    # ---- index ----
    if ar:
        h1 = "مكتبة المجتمع — ليسبات مفتوحة المصدر"
        sub = (f"{n} أداة AutoLISP مفتوحة المصدر من مؤلفين آخرين، أعيد توزيعها دون تعديل بموجب تراخيصها المفتوحة "
               "مع نسبة كل أداة لمؤلفها وذكر ترخيصها ومصدرها. هذه ليست منتجات CAD Lisp الأصلية؛ حقوق النشر تبقى لمؤلفيها.")
        search_ph, search_lbl, f_all = "ابحث بالاسم أو الأمر أو المؤلف...", "بحث المكتبة", "الكل"
        title = "مكتبة المجتمع — ليسبات أوتوكاد مفتوحة المصدر مجانية"
        desc = f"{n} أداة AutoLISP مفتوحة المصدر مجانية (MIT وGPL وApache وغيرها) مع المؤلف والترخيص والمصدر لكل أداة، تنزيل ZIP وشرح تثبيت بالعربية والإنجليزية."
    else:
        h1 = "Community Library — Open-Source LISP Tools"
        sub = (f"{n} open-source AutoLISP tools by other authors, redistributed unchanged under their open licenses "
               "with each author's name, license and source credited. These are not CAD Lisp originals; copyright stays with their authors.")
        search_ph, search_lbl, f_all = "Search by name, command or author...", "Search the library", "All"
        title = "Community Library — Free Open-Source AutoCAD LISP Tools"
        desc = (f"{n} free open-source AutoLISP tools (MIT, GPL, Apache and more), each credited to its author with license and source, "
                "ZIP download and English/Arabic install guide.")
    buttons = f'<button class="on" data-f="all">{f_all}</button>' + "".join(
        f'<button data-f="{c}">{esc(LIB_CATS[c][1 if ar else 0])}</button>'
        for c in LIB_CATS if any(x["cat"] == c for x in LIBRARY))
    groups = ""
    for c in LIB_CATS:
        items = [x for x in LIBRARY if x["cat"] == c]
        if not items:
            continue
        groups += f"""<div data-group="{c}"><h2 class="sec" style="margin-top:34px">{esc(LIB_CATS[c][1 if ar else 0])} ({len(items)})</h2>
<div class="grid" style="margin-top:16px">{''.join(lib_card(x, lang) for x in items)}</div></div>"""
    body = f"""{crumbs([(t['home'], pre + '/'), (t['library'], None)])}
<section class="block"><div class="wrap"><h1 class="sec">{h1}</h1>
<p class="sub">{sub}</p>
<input class="search" id="search" type="search" placeholder="{search_ph}" aria-label="{search_lbl}">
<div class="filters">{buttons}</div>
{groups}</div></section>
<div class="wrap">{adslot(lang)}</div>"""
    emit(pre + "/library/", title, desc, body, lang=lang,
         jsonld={"@context": "https://schema.org", "@type": "CollectionPage", "name": title,
                 "description": desc, "url": BASE + pre + "/library/", "inLanguage": lang})

    # ---- tool pages ----
    for tool in LIBRARY:
        cat = LIB_CATS[tool["cat"]][1 if ar else 0]
        desc_main = tool["ar"] if ar else tool["desc"]
        other = (f'<p class="ar" dir="ltr" lang="en">{esc(tool["desc"])}</p>' if ar
                 else f'<p class="ar" dir="rtl" lang="ar">{esc(tool["ar"])}</p>')
        lic_url = LICENSE_URLS.get(tool["license"], "")
        lic_link = (f'<a href="{lic_url}" rel="noopener" target="_blank">{esc(tool["license"])}</a>'
                    if lic_url else esc(tool["license"]))
        if ar:
            h_what, h_how, h_attr = "ماذا تفعل الأداة", "التثبيت والاستخدام", "النسبة والترخيص"
            install = (f"نزّل حزمة ZIP وفك ضغطها في مجلد دائم، ثم اكتب APPLOAD في أوتوكاد واختر ملف أو ملفات "
                       f"<code>{esc(tool['files'])}</code> واضغط Load (وأضفها إلى Startup Suite للتحميل التلقائي)، "
                       f"ثم اكتب الأمر: {esc(tool['cmds'])}. جرّب أولاً على نسخة من رسمك.")
            attr = (f"هذه أداة مفتوحة المصدر من طرف ثالث، عمل أصلي للمؤلف <b>{esc(tool['author'])}</b>، "
                    f"أعيد توزيعها هنا دون تعديل بموجب ترخيص {lic_link}؛ نص الترخيص الكامل داخل الحزمة في ملف LICENSE.txt. "
                    f"حقوق النشر تبقى للمؤلف، والأداة مقدَّمة كما هي دون أي ضمان من CAD Lisp. "
                    f"اختبرها على نسخة من رسمك قبل أي استخدام إنتاجي واحتفظ بنسخك الاحتياطية.")
            dl = "تنزيل الحزمة المجانية ZIP"
            note = "تنزيل مجاني دون حساب. الحزمة ZIP تحتوي الملف الأصلي دون تعديل وملف LICENSE.txt وشرحاً بالإنجليزية والعربية."
            spec_rows = [("المؤلف", esc(tool["author"])), ("الترخيص", lic_link),
                         ("التصنيف", esc(cat)), ("الأمر / الأوامر", f'<span class="cmd">{esc(tool["cmds"])}</span>'),
                         ("الملفات", esc(tool["files"])), ("المتطلبات", esc(tool["req"])),
                         ("المصدر (مستودع المؤلف)", f'<a href="{esc(tool["source"])}" rel="noopener" target="_blank">GitHub</a>'),
                         ("صفحة الأداة في eplisp", f'<a href="{esc(tool["eplisp"])}" rel="noopener" target="_blank">eplisp.com</a>')]
            back = "عودة إلى مكتبة المجتمع"
        else:
            h_what, h_how, h_attr = "What it does", "Install and use", "Attribution and license"
            install = (f"Download the ZIP and extract it to a permanent folder, then type APPLOAD in AutoCAD, "
                       f"select <code>{esc(tool['files'])}</code> and click Load (add it to the Startup Suite to auto-load), "
                       f"then type the command: {esc(tool['cmds'])}. Test on a copy of your drawing first.")
            attr = (f"This is a third-party open-source tool, original work by <b>{esc(tool['author'])}</b>, "
                    f"redistributed here unchanged under the {lic_link} license; the full license text is inside the package as LICENSE.txt. "
                    f"Copyright stays with the author, and the tool is provided as-is with no warranty from CAD Lisp. "
                    f"Test it on a copy of your drawing before production use and keep your own backups.")
            dl = "Download free ZIP package"
            note = "Free download, no account needed. The ZIP contains the original file unchanged, LICENSE.txt and an English/Arabic README."
            spec_rows = [("Author", esc(tool["author"])), ("License", lic_link),
                         ("Category", esc(cat)), ("Command(s)", f'<span class="cmd">{esc(tool["cmds"])}</span>'),
                         ("Files", esc(tool["files"])), ("Requirements", esc(tool["req"])),
                         ("Source (author repository)", f'<a href="{esc(tool["source"])}" rel="noopener" target="_blank">GitHub</a>'),
                         ("Catalogued via eplisp", f'<a href="{esc(tool["eplisp"])}" rel="noopener" target="_blank">eplisp.com</a>')]
            back = "Back to the Community Library"
        spec = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in spec_rows)
        body = f"""{crumbs([(t['home'], pre + '/'), (t['library'], pre + '/library/'), (tool['title'], None)])}
<div class="wrap"><div class="prod">
<div class="main"><div class="cover"><img src="/assets/covers/lib-{tool['cat']}.svg" alt="{esc(cat)}" loading="lazy" width="800" height="800"></div>
<h1>{esc(tool['title'])}</h1>
<div class="row"><span class="badge cat">{esc(cat)}</span><span class="badge free">{esc(tool['license'])}</span></div>
<h2>{h_what}</h2><p>{esc(desc_main)}</p>{other}
<h2>{h_how}</h2><p>{install}</p>
<h2>{h_attr}</h2><p class="notice">{attr}</p>
<p><a href="{pre}/library/">&larr; {back}</a></p></div>
<aside class="side"><span class="price free">{t['free']}</span>
<p><a class="btn green" href="/downloads/{tool['slug']}.zip" download>{dl}</a></p>
<p class="ar">{note}</p>
<table class="spec">{spec}</table></aside>
</div></div>
<div class="wrap">{adslot(lang)}</div>"""
        org = any(w in tool["author"] for w in ("Community", "Source", "LetsBIMtogether"))
        jsonld = {"@context": "https://schema.org", "@type": "SoftwareApplication",
                  "name": tool["title"], "description": desc_main,
                  "applicationCategory": "DesignApplication", "operatingSystem": "Windows",
                  "author": {"@type": "Organization" if org else "Person", "name": tool["author"]},
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                  "downloadUrl": f"{BASE}/downloads/{tool['slug']}.zip",
                  "url": f"{BASE}{pre}/library/{tool['slug']}/", "inLanguage": lang}
        if lic_url:
            jsonld["license"] = lic_url
        emit(f"{pre}/library/{tool['slug']}/", tool["title"], desc_main[:160], body,
             lang=lang, jsonld=jsonld, og_image=f"{BASE}/assets/covers/lib-{tool['cat']}.svg")


def esc(s): return html.escape(str(s), quote=True)

ICONS = {
 "dim": '<path d="M4 20h16M6 20v-4m12 4v-4M6 16l4-3 4 3 4-3" stroke-width="1.6"/>',
 "ruler": '<rect x="3" y="9" width="18" height="6" rx="1"/><path d="M7 9v3m4-3v3m4-3v3m4-3v3"/>',
 "count": '<path d="M5 5h14M5 12h14M5 19h9"/><circle cx="18" cy="19" r="2"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/>',
 "text": '<path d="M5 6V4h14v2M12 4v16m-3 0h6"/>',
 "toolbox": '<rect x="3" y="8" width="18" height="11" rx="2"/><path d="M9 8V6a3 3 0 016 0v2M3 13h18"/>',
 "calc": '<rect x="6" y="3" width="12" height="18" rx="2"/><path d="M9 7h6M9 12h.01M12 12h.01M15 12h.01M9 16h.01M12 16h.01M15 16h.01"/>',
 "blocks": '<rect x="4" y="4" width="7" height="7"/><rect x="13" y="4" width="7" height="7"/><rect x="4" y="13" width="7" height="7"/><rect x="13" y="13" width="7" height="7"/>',
 "beam": '<path d="M4 5h16M4 19h16M12 5v14M8 5v4m8-4v4M8 19v-4m8 4v-4"/>',
 "plan": '<rect x="4" y="4" width="16" height="16"/><path d="M4 12h8V4m0 8h8m-8 0v8"/>',
 "pencil": '<path d="M4 20l1-4L16 5l3 3L8 19l-4 1z"/><path d="M14 7l3 3"/>',
}
def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS.get(name, ICONS["blocks"])}</svg>'

CSS = """
:root{--navy:#011936;--blue:#0d6463;--cyan:#1c7572;--amber:#F9DC5C;--red:#ED254E;--mint:#C2EABD;--bg:#f7f8f5;--card:#fff;--ink:#011936;--muted:#51606e;--line:#dde3da;--green:#0d6463}
*{box-sizing:border-box}body{margin:0;font-family:'DM Sans',system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.65}
h1,h2,h3,.logo{font-family:'Space Grotesk','DM Sans',system-ui,sans-serif}
code,.cmd,.cmdline{font-family:'JetBrains Mono',ui-monospace,Consolas,monospace}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
.topbar{background:var(--navy);color:#d8e6f2;font-size:.9rem;border-bottom:3px solid var(--amber)}.topbar .wrap{display:flex;justify-content:space-between;gap:16px;padding-top:8px;padding-bottom:8px;flex-wrap:wrap}
header.site{background:var(--navy);color:#fff}
header.site .wrap{display:flex;align-items:center;gap:28px;padding-top:14px;padding-bottom:14px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:12px;color:#fff;font-size:1.7rem;font-weight:700;letter-spacing:.3px}
.logo:hover{text-decoration:none}.logo .mark{width:44px;height:44px;border:2px solid var(--amber);border-radius:10px;display:grid;place-items:center;color:var(--amber)}
.logo small{display:block;font-size:.72rem;font-weight:600;color:var(--mint);letter-spacing:1.6px;text-transform:uppercase;font-family:'JetBrains Mono',monospace}
nav.main{display:flex;gap:20px;flex-wrap:wrap;margin-inline-start:auto;align-items:center}
nav.main a{color:#e8f3fc;font-weight:600}nav.main a:hover{color:var(--amber);text-decoration:none}
.cartbtn{background:var(--amber);color:var(--navy)!important;padding:8px 16px;border-radius:999px;font-weight:800}
.langswitch{border:1.5px solid var(--mint);color:var(--mint)!important;padding:6px 14px;border-radius:999px;font-weight:700}
.langswitch:hover{background:var(--mint);color:var(--navy)!important;text-decoration:none}
.hero{background:linear-gradient(135deg,#011936 0%,#06304d 60%,#0d6463 100%);color:#fff;position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(194,234,189,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(194,234,189,.08) 1px,transparent 1px);background-size:36px 36px}
.hero .wrap{position:relative;padding:64px 20px 56px}
.hero h1{font-size:2.6rem;line-height:1.2;margin:0 0 14px;max-width:760px}
.hero p{font-size:1.15rem;color:#d7e9f7;max-width:720px;margin:0 0 26px}
.cmdline{display:inline-block;background:rgba(0,0,0,.45);border:1px solid rgba(249,220,92,.5);border-radius:10px;padding:10px 16px;color:var(--mint);font-size:.95rem;margin:0 0 26px;direction:ltr;text-align:left}
.cmdline b{color:var(--amber);font-weight:600}
.cmd{display:inline-block;background:var(--navy);color:var(--amber);border-radius:6px;padding:2px 10px;font-size:.82rem;font-weight:600;direction:ltr}
.btn{display:inline-block;background:var(--amber);color:var(--navy);font-weight:800;padding:13px 26px;border-radius:10px;border:0;cursor:pointer;font-size:1rem;font-family:inherit}
.btn:hover{text-decoration:none;filter:brightness(1.06)}
.btn.ghost{background:transparent;color:#fff;border:2px solid rgba(255,255,255,.55);margin-inline-start:10px}
.btn.blue{background:var(--blue);color:#fff}.btn.green{background:var(--green);color:#fff}
.btn.small{padding:9px 18px;font-size:.95rem}
section.block{padding:44px 0 8px}
h1.sec,h2.sec{font-size:1.7rem;margin:0 0 6px}.sub{color:var(--muted);margin:0 0 22px;max-width:760px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;display:flex;flex-direction:column;gap:10px;box-shadow:0 2px 10px rgba(1,25,54,.06)}
.card .cover{height:120px;border-radius:12px;background:linear-gradient(135deg,#011936,#0d6463);color:var(--amber);display:grid;place-items:center}
.card .cover .ic{width:54px;height:54px}
.card .cover{height:180px;overflow:hidden}.card .cover img,.prod .cover img{width:100%;height:100%;object-fit:cover;display:block}.post .cover{border-radius:14px;overflow:hidden;margin:18px 0}.post .cover img{width:100%;display:block}
.card h3{margin:0;font-size:1.08rem;line-height:1.4}.card p{margin:0;color:var(--muted);font-size:.95rem;flex:1}
.badge{display:inline-block;font-size:.75rem;font-weight:800;letter-spacing:.6px;text-transform:uppercase;padding:3px 10px;border-radius:999px}
.badge.free{background:var(--mint);color:#0b4f3a}.badge.premium{background:var(--amber);color:var(--navy)}.badge.cat{background:#e6f0fa;color:var(--blue)}
.price{font-size:1.35rem;font-weight:800}.price.free{color:var(--green)}
.row{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.cats{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.catcard{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:26px}
.catcard .ic{width:40px;height:40px;color:var(--blue)}
.catcard h3{margin:10px 0 6px}.catcard p{color:var(--muted);margin:0 0 14px}
.pill{display:inline-block;border:1.5px solid var(--blue);border-radius:999px;padding:6px 16px;font-weight:700;margin-inline-end:8px}
.pill:hover{background:var(--blue);color:#fff;text-decoration:none}
.adslot{margin:34px auto;max-width:970px;min-height:90px;border:1.5px dashed #b9cadd;border-radius:12px;display:grid;place-items:center;color:#8aa2ba;font-size:.85rem;background:#eef4fa;text-align:center;padding:12px}
article.post,.page{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:34px;margin:34px 0}
article.post h1,.page h1{margin-top:0;line-height:1.3}
article.post h2{margin-top:28px}
.ar{color:var(--muted)}
.crumbs{font-size:.9rem;color:var(--muted);margin:22px 0 0}
.prod{display:grid;grid-template-columns:1fr 340px;gap:28px;margin:26px 0}
.prod .main,.prod .side{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:30px}
.prod .cover{height:340px;overflow:hidden;border-radius:14px;background:linear-gradient(135deg,#011936,#0d6463);color:var(--amber);display:grid;place-items:center;margin-bottom:20px}
.prod .cover .ic{width:96px;height:96px}
.side .price{font-size:2rem}
.spec{width:100%;border-collapse:collapse;font-size:.95rem}.spec td{padding:8px 4px;border-bottom:1px solid var(--line)}.spec td:first-child{color:var(--muted);width:42%}
ul.feat{padding-inline-start:20px}ul.feat li{margin:6px 0}
.filters{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 22px}
.filters button{border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:8px 18px;font-weight:700;cursor:pointer;color:var(--ink);font-family:inherit}
.filters button.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.search{width:100%;max-width:520px;padding:13px 18px;border:1.5px solid var(--line);border-radius:12px;font-size:1rem;margin:0 0 18px;font-family:inherit}
form.order{display:grid;gap:14px;max-width:640px}
form.order label{font-weight:700}
form.order input,form.order textarea,form.order select{width:100%;padding:12px 14px;border:1.5px solid var(--line);border-radius:10px;font-size:1rem;font-family:inherit}
footer.site{background:var(--navy);color:#d8e6f2;margin-top:56px}
footer.site .wrap{padding:40px 20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:26px}
footer.site a{color:#e8f3fc;display:block;margin:6px 0}
footer.site h4{color:#fff;margin:0 0 12px}
.legal{border-top:1px solid rgba(255,255,255,.15);font-size:.85rem;color:#9db8d2}
.legal .wrap{padding:16px 20px;display:block}
.toast{position:fixed;bottom:22px;inset-inline-end:22px;background:var(--navy);color:#fff;padding:14px 20px;border-radius:12px;box-shadow:0 8px 30px rgba(0,0,0,.25);display:none;z-index:50}
.notice{background:#fff8e1;border:1.5px solid var(--amber);border-radius:12px;padding:16px 18px}
.card .meta{color:var(--muted);font-size:.88rem;margin:0}
@media(max-width:820px){.prod{grid-template-columns:1fr}.hero h1{font-size:2rem}nav.main{margin-inline-start:0}}
"""

JS = """
function cart(){try{return JSON.parse(localStorage.getItem('cad-lisp_cart')||'[]')}catch(e){return[]}}
function saveCart(c){localStorage.setItem('cad-lisp_cart',JSON.stringify(c));paintCart()}
function paintCart(){var n=cart().length;document.querySelectorAll('.cartcount').forEach(function(e){e.textContent=n})}
function toast(m){var t=document.getElementById('toast');if(!t)return;t.textContent=m;t.style.display='block';setTimeout(function(){t.style.display='none'},2600)}
function addToCart(slug,name,price){var c=cart();if(c.some(function(i){return i.slug===slug})){toast(L.already);return}c.push({slug:slug,name:name,price:price});saveCart(c);toast(L.added+name)}
document.addEventListener('DOMContentLoaded',function(){paintCart();
 var f=document.querySelectorAll('.filters button');
 f.forEach(function(b){b.addEventListener('click',function(){f.forEach(function(x){x.classList.remove('on')});b.classList.add('on');filterCards()})});
 var s=document.getElementById('search');if(s)s.addEventListener('input',filterCards);
});
function filterCards(){var on=document.querySelector('.filters button.on');var f=on?on.dataset.f:'all';
 var q=(document.getElementById('search')||{}).value||'';q=q.toLowerCase();
 document.querySelectorAll('[data-card]').forEach(function(c){
  var ok=(f==='all'||c.dataset.card.split(' ').indexOf(f)>-1)&&c.textContent.toLowerCase().indexOf(q)>-1;
  c.style.display=ok?'':'none';});
 document.querySelectorAll('[data-group]').forEach(function(g){
  var any=false;g.querySelectorAll('[data-card]').forEach(function(c){if(c.style.display!=='none')any=true});
  g.style.display=any?'':'none';});}
"""

UI = {
 "en": dict(dir="ltr", home="Home", shop="Shop", tutorials="Tutorials", about="About", contact="Contact",
   cart="Cart", library="Library", free="Free", premium="Premium", download="Download", view="View details",
   topbar="Free AutoLISP routines, blocks and plans — new resources added regularly",
   tagline="AutoCAD Resources Store", switch="عربي",
   store="Store", learn="Learn", legal="Legal", faq="FAQ",
   footer_about="Original AutoLISP routines, block libraries and editable floor plans for engineers, architects and CAD drafters.",
   free_lisp="Free LISP routines", prem_lisp="Premium LISP add-ons", free_blocks="Free blocks",
   prem_blocks="Premium blocks", free_plans="Free plans", prem_plans="Premium plans",
   about_full="About CAD Lisp", contact_us="Contact us", privacy="Privacy Policy", terms="Terms of Use",
   refund="Refund Policy", license="License", dmca="Copyright / DMCA",
   legal_line="AutoCAD is a registered trademark or trademark of Autodesk, Inc., and/or its subsidiaries and/or affiliates in the USA and/or other countries. CAD Lisp is not affiliated with, authorized by, endorsed by, or sponsored by Autodesk, Inc. Plans are design resources, not site-approved construction documents; always have work reviewed by a licensed engineer under your local codes.",
   ad="Advertisement", already="Already in your cart", added="Added to cart: "),
 "ar": dict(dir="rtl", home="الرئيسية", shop="المتجر", tutorials="الشروحات", about="من نحن", contact="اتصل بنا",
   cart="السلة", library="المكتبة", free="مجاني", premium="مدفوع", download="تنزيل", view="عرض التفاصيل",
   topbar="ليسبات وبلوكات ومخططات أوتوكاد مجانية ومدفوعة — موارد جديدة بانتظام",
   tagline="متجر موارد أوتوكاد", switch="EN",
   store="المتجر", learn="تعلّم", legal="قانوني", faq="الأسئلة الشائعة",
   footer_about="ليسبات AutoLISP أصلية ومكتبات بلوكات ومخططات قابلة للتعديل للمهندسين والمعماريين ورسامي الكاد.",
   free_lisp="ليسبات مجانية", prem_lisp="إضافات ليسب مدفوعة", free_blocks="بلوكات مجانية",
   prem_blocks="بلوكات مدفوعة", free_plans="مخططات مجانية", prem_plans="مخططات مدفوعة",
   about_full="من نحن — CAD Lisp", contact_us="اتصل بنا", privacy="سياسة الخصوصية", terms="شروط الاستخدام",
   refund="سياسة الاسترداد", license="الترخيص", dmca="حقوق النشر / DMCA",
   legal_line="AutoCAD علامة تجارية مسجلة لشركة Autodesk, Inc. و/أو شركاتها التابعة في الولايات المتحدة و/أو دول أخرى. موقع CAD Lisp غير تابع لشركة Autodesk, Inc. وغير معتمد أو مؤيد أو مدعوم منها. المخططات موارد تصميم وليست مستندات تنفيذ معتمدة للموقع؛ يجب دائماً مراجعة العمل من مهندس مرخص وفق أكواد منطقتك.",
   ad="إعلان", already="موجود في سلتك أصلاً", added="أُضيف إلى السلة: "),
}

def prefix(lang): return "/ar" if lang == "ar" else ""
def counterpart(path, lang):
    if lang == "en":
        return "/ar/" if path == "/" else "/ar" + path
    return "/" if path in ("/ar/", "/ar") else path[3:]

def page(path, title, desc, body, lang="en", jsonld=None, og_image=None):
    t = UI[lang]; pre = prefix(lang)
    url = BASE + path
    en_url = BASE + (path if lang == "en" else counterpart(path, lang))
    ar_url = BASE + (path if lang == "ar" else counterpart(path, lang))
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | CAD Lisp</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="ar" href="{ar_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CAD Lisp">
<meta property="og:title" content="{esc(title)} | CAD Lisp">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image or BASE + '/assets/og-cover.svg'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=JetBrains+Mono:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<meta name="google-site-verification" content="WJLpZWIi-sPSE2Ej5B-LwyfevepXlX5r8UeE2wu60n0">
<meta name="google-adsense-account" content="{ADSENSE}">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE}" crossorigin="anonymous"></script>
<style>{CSS}</style>
{ld}
</head>
<body>
<div class="topbar"><div class="wrap"><span>{t['topbar']}</span><span class="cmd">Command: <b>KDIM</b></span></div></div>
<header class="site"><div class="wrap">
<a class="logo" href="{pre}/"><span class="mark">{icon('layers')}</span><span>CAD Lisp<small>{t['tagline']}</small></span></a>
<nav class="main">
<a href="{pre}/shop/">{t['shop']}</a><a href="{pre}/library/">{t['library']}</a><a href="{pre}/blocks-library/">{'Blocks Library' if lang=='en' else 'مكتبة البلوكات'}</a><a href="{pre}/lisp/">LISP</a><a href="{pre}/blocks/">{'Blocks' if lang=='en' else 'بلوكات'}</a><a href="{pre}/plans/">{'Plans' if lang=='en' else 'مخططات'}</a>
<a href="{pre}/blog/">{t['tutorials']}</a><a href="{pre}/about/">{t['about']}</a><a href="{pre}/contact/">{t['contact']}</a>
<a class="langswitch" href="{counterpart(path, lang)}" hreflang="{'ar' if lang=='en' else 'en'}">{t['switch']}</a>
<a class="cartbtn" href="{pre}/cart/">{t['cart']} (<span class="cartcount">0</span>)</a>
</nav></div></header>
{body}
<footer class="site"><div class="wrap">
<div><h4>CAD Lisp</h4><p>{t['footer_about']}</p></div>
<div><h4>{t['store']}</h4><a href="{pre}/lisp/free/">{t['free_lisp']}</a><a href="{pre}/lisp/premium/">{t['prem_lisp']}</a><a href="{pre}/blocks/free/">{t['free_blocks']}</a><a href="{pre}/blocks/premium/">{t['prem_blocks']}</a><a href="{pre}/plans/free/">{t['free_plans']}</a><a href="{pre}/plans/premium/">{t['prem_plans']}</a></div>
<div><h4>{t['learn']}</h4><a href="{pre}/blog/">{t['tutorials']}</a><a href="{pre}/faq/">{t['faq']}</a><a href="{pre}/about/">{t['about_full']}</a><a href="{pre}/contact/">{t['contact_us']}</a></div>
<div><h4>{t['legal']}</h4><a href="{pre}/privacy-policy/">{t['privacy']}</a><a href="{pre}/terms/">{t['terms']}</a><a href="{pre}/refund-policy/">{t['refund']}</a><a href="{pre}/license/">{t['license']}</a><a href="{pre}/dmca/">{t['dmca']}</a></div>
</div><div class="legal"><div class="wrap">© {datetime.date.today().year} CAD Lisp. {t['legal_line']}</div></div></footer>
<div class="toast" id="toast"></div>
<script>var L={{already:{json.dumps(t['already'], ensure_ascii=False)},added:{json.dumps(t['added'], ensure_ascii=False)}}};{JS}</script>
</body></html>"""

def adslot(lang="en"):
    return f'<div class="adslot" aria-label="{UI[lang]["ad"]}">{UI[lang]["ad"]}</div>'

def price_html(p, lang="en"):
    if p["tier"] == "free":
        return f'<span class="price free">{UI[lang]["free"]}</span>'
    return f'<span class="price">${p["price"]}</span>'

def pname(p, lang): return AR_PRODUCTS[p["slug"]][0] if lang == "ar" else p["name"]
def pshort(p, lang): return p["ar"] if lang == "ar" else p["short"]

def card(p, lang="en"):
    t = UI[lang]; pre = prefix(lang)
    cmd = f'<span class="cmd">{esc(p["command"])}</span>' if p.get("command") else ""
    return f"""<div class="card" data-card="{p['cat']} {p['tier']}">
<div class="cover"><a href="{pre}/product/{p['slug']}/"><img src="/assets/covers/{p['slug']}.webp" alt="{esc(pname(p, lang))}" loading="lazy" width="640" height="640"></a></div>
<div class="row"><span class="badge cat">{(CATSHORT if lang=='en' else CATSHORT_AR)[p['cat']]}</span><span class="badge {p['tier']}">{t[p['tier']]}</span>{cmd}</div>
<h3><a href="{pre}/product/{p['slug']}/">{esc(pname(p, lang))}</a></h3>
<p>{esc(pshort(p, lang))}</p>
<div class="row">{price_html(p, lang)}<a class="btn blue small" href="{pre}/product/{p['slug']}/">{t['download'] if p['tier']=='free' else t['view']}</a></div>
</div>"""

def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return path

URLS = []
def emit(path, title, desc, body, lang="en", jsonld=None, og_image=None):
    write(path.rstrip("/") + "/index.html" if path != "/" else "/index.html",
          page(path, title, desc, body, lang=lang, jsonld=jsonld, og_image=og_image))
    URLS.append(path)

def crumbs(items):
    return '<div class="wrap"><p class="crumbs">' + " &rsaquo; ".join(
        f'<a href="{u}">{esc(t)}</a>' if u else esc(t) for t, u in items) + "</p></div>"

EN_PAGES = [
 ("/about/", "About CAD Lisp", "What CAD Lisp is, who it serves, and how its original AutoLISP routines, blocks and plans are made and checked.",
  """<h1>About CAD Lisp</h1>
<p>CAD Lisp is a specialist store for engineers, architects and CAD drafters who work with AutoCAD software. It publishes original AutoLISP routines, clean metric block libraries and editable floor plans, in free and premium sections, together with practical tutorials written from real project work.</p>
<p>Every routine here is written for a real drafting problem — dimension control, counting, layer discipline, text cleanup, quantity checks — and is built to professional safety rules: only the objects you select are touched, destructive actions ask for confirmation, work is grouped into a single UNDO step, and your drawing is never saved automatically. Block libraries are drawn in metres with consistent layers, and plans are editable files with clean dimensions, not locked images.</p>
<p>CAD Lisp grows every week: new free routines, larger premium packs and new tutorials. If there is a repetitive AutoCAD task eating your hours, tell us through the contact page — it may become the next routine.</p>"""),
 ("/contact/", "Contact CAD Lisp", "Contact CAD Lisp for product support, custom LISP requests, plan orders and licensing questions.",
  """<h1>Contact CAD Lisp</h1>
<p>Questions about a product, a custom AutoLISP request, a plan order or licensing? Send the form below and we will reply by email. For product support, include the product name, your AutoCAD version and what happened, step by step.</p>
<form class="order" name="contact" method="POST" data-netlify="true" action="{pre}/thanks/">
<input type="hidden" name="form-name" value="contact">
<label>Your name<input name="name" required></label>
<label>Email<input type="email" name="email" required></label>
<label>Subject<input name="subject" required></label>
<label>Message<textarea name="message" rows="6" required></textarea></label>
<button class="btn blue" type="submit">Send message</button></form>"""),
 ("/faq/", "Frequently Asked Questions", "How downloads, premium orders, licensing, compatibility and support work at CAD Lisp.",
  """<h1>Frequently Asked Questions</h1>
<h2>Are the free files really free?</h2><p>Yes. Free routines, blocks and sample plans download directly from their product pages with no account and no unlock steps. They are licensed for use in your own and client work; you may not resell or re-upload the files themselves.</p>
<h2>How do premium orders work?</h2><p>Add premium items to the cart and send the checkout/order form. We confirm availability, final price and delivery time by email before any payment. Digital files are then delivered by email with the license terms. Products marked in preparation are waiting-list only; no payment is taken for them now.</p>
<h2>Which AutoCAD versions are supported?</h2><p>LISP routines need AutoCAD software with AutoLISP support on Windows (full AutoCAD, and AutoCAD LT from the 2024 release). DXF block and plan files open in most CAD software. Each product page states its command and format.</p>
<h2>Are plans ready for construction?</h2><p>No. Plans are editable design resources. Foundations, structure, services, permits and local code compliance must be designed and approved by a licensed engineer in your country before construction.</p>
<h2>Can you write a custom routine for my office?</h2><p>Yes — describe the repetitive task through the contact page, with a sample drawing if possible, and we will reply with feasibility, price and time.</p>"""),
 ("/privacy-policy/", "Privacy Policy", "How CAD Lisp handles contact and order data, cookies, and Google AdSense advertising cookies and opt-out choices.",
  """<h1>Privacy Policy</h1>
<p>Last updated: """ + TODAY + """</p>
<h2>Data we collect</h2><p>CAD Lisp is a static website. We collect only what you send us through the contact and order forms: your name, email address, order details and message. Form submissions are processed by our hosting provider (Netlify) and used solely to reply, confirm orders and deliver products. We do not sell personal data.</p>
<h2>Cookies and advertising</h2><p>Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits to this site and/or other sites on the Internet. You may opt out of personalised advertising by visiting Google Ads Settings (adssettings.google.com). You can also control cookies through your browser settings; disabling cookies may affect cart storage, which uses your browser's local storage only on your device.</p>
<h2>Analytics and logs</h2><p>Our hosting provider may keep standard server logs (IP address, browser type, pages requested) for security and operation. We use aggregate information to understand which resources are useful.</p>
<h2>Your rights</h2><p>You may ask us to correct or delete the personal data you sent us by writing through the contact page. We respond within a reasonable time.</p>"""),
 ("/terms/", "Terms of Use", "Terms for using CAD Lisp, its downloads, premium orders and design resources.",
  """<h1>Terms of Use</h1>
<p>By using CAD Lisp you agree to these terms. Products are digital files and design resources supplied under the CAD Lisp license. Free and premium files may be used in your own and client drawings; the files themselves may not be resold, redistributed, re-uploaded or bundled into other products.</p>
<p>Software routines are supplied as-is. Test them on a copy of a drawing before production use and keep your own backups; to the maximum extent permitted by law, CAD Lisp is not liable for data loss arising from use of the files. Plans are not site-approved construction documents: structural design, services, permits and code compliance remain the responsibility of a licensed engineer in your jurisdiction.</p>
<p>Prices are in US dollars. Premium orders are confirmed by email with final price and delivery details before payment. We may update these terms; the version on this page applies.</p>"""),
 ("/refund-policy/", "Refund Policy", "Refunds for digital downloads, premium products and design services at CAD Lisp.",
  """<h1>Refund Policy</h1>
<p>Free products carry no charge and therefore no refund. For premium digital files, if a file is defective, will not open, or materially does not match its product description, contact us within 14 days of delivery and we will repair, replace or refund it. Because digital files cannot be returned, refunds are not offered for change of mind after successful delivery and download.</p>
<p>For the custom plan design service, the deposit covers design work started; if we cannot deliver the agreed scope, the undelivered portion is refunded. Waiting-list requests involve no payment and can be withdrawn at any time.</p>"""),
 ("/license/", "License", "The CAD Lisp license for free and premium routines, blocks and plans.",
  """<h1>CAD Lisp License</h1>
<p>When you download or buy a CAD Lisp product you receive a non-exclusive license, not ownership of the copyright.</p>
<ul class="feat">
<li>You may use routines, blocks and plans in your own drawings and in client project drawings, including commercial work.</li>
<li>You may modify files for your own projects.</li>
<li>You may not resell, redistribute, re-upload, share or bundle the original files, free or premium, whether modified or not.</li>
<li>Free does not mean public domain; the same redistribution limits apply.</li>
<li>Plans must be reviewed and adapted by a licensed engineer under your local codes before construction.</li>
</ul>"""),
 ("/dmca/", "Copyright and DMCA", "How to report copyright concerns about content on CAD Lisp.",
  """<h1>Copyright / DMCA</h1>
<p>CAD Lisp publishes original routines, blocks and plans. If you believe content on this site infringes your copyright, send a notice through the contact page identifying the work, the exact URL, your contact details and a statement that you are the rights holder or authorised to act for them. We review notices promptly and remove infringing material where the claim is established.</p>"""),
 ("/thanks/", "Thank You", "Your message or order request has been received by CAD Lisp.",
  """<h1>Thank you</h1><p>Your message has been received. We reply by email, usually within two working days. Meanwhile, browse the <a href="{pre}/lisp/free/">free LISP routines</a> or the <a href="{pre}/blog/">tutorials</a>.</p>"""),
]

# Arabic articles: slug -> (title, desc, [(heading, text), ...])
AR_ARTICLES = {
 "how-to-install-autolisp": ("كيفية تثبيت وتشغيل ليسب AutoLISP في برنامج أوتوكاد",
  "شرح APPLOAD خطوة بخطوة: تحميل ملف .lsp مرة واحدة، إضافته إلى Startup Suite ليُحمَّل مع كل ملف، وحل خطأ Unknown command الشائع.",
  [("ما هو ملف AutoLISP؟", "روتين AutoLISP برنامج نصي عادي بامتداد .lsp. عند تحميله في برنامج أوتوكاد يعرّف أمراً جديداً أو أكثر تكتبه في سطر الأوامر تماماً كالأوامر المدمجة. ولأن الملف نص عادي، يمكنك فتحه بالمفكرة وقراءة ما يفعله قبل تشغيله — عادة حسنة مع أي روتين تنزّله."),
   ("التحميل مرة واحدة بـAPPLOAD", "اكتب APPLOAD واضغط Enter. في النافذة، تصفح إلى ملف .lsp وحدّده واضغط Load. رسالة في سطر الأوامر تؤكد التحميل، ومعظم الروتينات الاحترافية تطبع اسم أمرها هناك. أغلق النافذة واكتب الأمر. إن ظهر Unknown command فالملف لم يُحمَّل: تأكد أنك حددت ملف .lsp نفسه لا أرشيف zip، وأنه لا توجد رسالة أمان بانتظار إجابتك."),
   ("جعله دائماً بـStartup Suite", "التحميل مرة واحدة يدوم للجلسة الحالية فقط. لتحميل الروتين مع كل ملف، افتح APPLOAD مجدداً واضغط زر Contents في Startup Suite واختر Add وحدّد ملف .lsp نفسه. من حينها يحمّله أوتوكاد تلقائياً. احتفظ بالملف في مجلد ثابت — إن نقلته أو حذفته صار إدخال Startup Suite يشير إلى لا شيء واختفى الأمر."),
   ("رسائل الأمان والمواقع الموثوقة", "قد تسأل إصدارات أوتوكاد الحديثة قبل تحميل كود من خارج المواقع الموثوقة. اختر Always Load فقط لملفات من مصادر تثق بها، وفكّر في إضافة مجلد روتيناتك ضمن Options ثم Files ثم Trusted Locations. لا تحمّل أبداً روتيناً لا تستطيع قراءته أو لا تعرف مصدره."),
   ("الاختبار على نسخة أولاً", "قبل استخدام أي روتين جديد على مشروع حي، افتح نسخة من مخطط وشغّل الأمر وتحقق من النتيجة. الروتينات الجيدة تجمع عملها في خطوة UNDO واحدة ولا تحفظ ملفك نيابة عنك أبداً. إن حذف روتين أو عدّل عناصر كثيرة دون سؤال، فاعتبر ذلك علامة تحذير.")]),
 "measure-room-areas-autocad": ("كيفية قياس وتسمية مساحات الغرف في برنامج أوتوكاد",
  "أغلق حدود الغرف، سمِّ كل مساحة بالمتر المربع، أضف المحيطات للوزرات والتشطيبات، وتجنب فخ البوليلاين المفتوح الذي يفسد مجاميع المساحات بصمت.",
  [("ابدأ بحدود مغلقة", "قياس المساحة لا يكون صادقاً إلا بصدق الحدّ خلفه. محيط غرفة مرسوم بخطوط منفصلة، أو بوليلاين يبدو مغلقاً وليس كذلك، سيرفض إعطاء مساحة أو يعطي مساحة خاطئة. قبل القياس أغلق كل حدّ: حدّد محيطات الغرف وشغّل PolyClose الذي يغلق البوليلاينات الخفيفة المفتوحة دفعة واحدة ويبلّغ عن أي عنصر تخطاه."),
   ("سمِّ المساحة حيث يقرؤها الناس", "بعد إغلاق الحدود، اختر كل غرفة وضع تسميتها داخلها. يكتب AreaLabel المساحة بالمتر المربع مفترضاً أن وحدات رسمك بالمتر، فتحقق من الوحدات أولاً — مخطط بالمليمتر يُسمّى بالمتر خطأه مليون ضعف. اضبط TEXTSIZE على ارتفاع التسمية قبل البدء لأن التسمية تتبعه."),
   ("المحيط كمية أيضاً", "فعّل سطر المحيط فيعرض الاختيار نفسه طول الحدّ أيضاً. المحيط يحكم الوزرات وتشطيبات الجدران والكرانيش وحواف الدهان، فجولة واحدة حول المخطط تعطيك مساحة الأرضية وطول الجدار لكل غرفة."),
   ("تحقق من غرفة واحدة يدوياً", "أياً كانت الأداة، تحقق من غرفة واحدة بحساب يدوي أو بأمر AREA المدمج قبل الوثوق بالمجموعة. غرفة 4×3 متر يجب أن تقرأ 12.00 متراً مربعاً ومحيطها 14.00 متراً. هذا الفحص الذي يستغرق ثلاثين ثانية هو ما يفرّق مخططاً مقاساً عن مخطط مزيّن."),
   ("اجعل التسميات بيانات لا زخرفة", "تسميات المساحة كنص عادي تتقادم عند تغيّر التصميم. أعد التسمية بعد أي تحريك للجدران واحذف التسميات القديمة في الجولة نفسها. للجداول التي يجب أن تبقى حية استخدم الحقول أو أداة حصر — وتحقّق يدوياً من غرفة واحدة رغم ذلك.")]),
 "dimension-style-guide": ("شرح ستايلات الأبعاد: DIMSCALE وارتفاع النص وحجم السهم",
  "كيف تتفاعل DIMSCALE وDIMTXT وDIMASZ، ولماذا قد يضاعف تغيير قيمة واحدة مقياس أبعادك، وكيف تضبط ستايل أبعاد يطبع بوضوح بأي مقياس.",
  [("القيم الثلاث التي تتحكم في الحجم", "ثلاثة متغيرات أبعاد تقرر حجم ظهور أبعادك. DIMTXT ارتفاع النص، وDIMASZ حجم السهم، وDIMSCALE معامل عام يُطبَّق على النص والأسهم والفجوات والإزاحات معاً. ارتفاع النص المطبوع هو DIMTXT مضروباً في DIMSCALE ثم مقسوماً على مقياس الطباعة — ولهذا يبدو الستايل نفسه مثالياً في مخطط وصغيراً جداً في آخر."),
   ("فخ مضاعفة المقياس", "إن بدت الأبعاد صغيرة وضربت DIMSCALE وDIMTXT معاً في 1.5، كبر النص 2.25 ضعف لا 1.5. غيّر عنصر تحكم واحداً في كل مرة: استخدم DIMSCALE للحجم العام، ولا تلمس DIMTXT أو DIMASZ إلا عندما يحتاج النص أو الأسهم تأكيداً إضافياً نسبة لباقي العناصر."),
   ("اعمل عكسياً من الورق", "قرر ارتفاع النص الذي تريده على اللوحة المطبوعة أولاً — 2.5 إلى 3.5 مم مدى مريح لمعظم اللوحات المعمارية. اضربه في مقام مقياس الطباعة: عند 1:100، ‏3 مم على الورق تعني 0.30 م في الموديل. اضبط DIMTXT وDIMSCALE بحيث يساوي حاصل ضربهما ارتفاع الموديل ذاك، فتطبع أبعادك بالمقاس الذي اخترته تماماً."),
   ("التجاوزات مقابل الستايلات", "تغيير خصائص بعد يكتب تجاوزاً على ذلك البعد وحده؛ وتغيير الستايل يغيّر كل بعد يستخدمه. التجاوزات هي الأداة الصحيحة عندما تحتاج منطقة واحدة من المخطط أبعاداً أكبر، بينما الستايل المخصص أنظف عندما تشترك لوحة كاملة في الإعداد. أدوات مثل DimMaster تتيح لك فعل أيٍّ منهما قصداً لا صدفة."),
   ("احتفظ بمعيار مكتب واحد", "اختر ارتفاع نص واحداً وحجم سهم واحداً وخانتين عشريتين للمتر، واكتبها، واجعل كل مشروع يبدأ من ذلك القالب. الاتساق هو ما يجعل مجموعة مخططات تبدو احترافية قبل أن يقرأ أحد رقماً واحداً.")]),
 "plot-scale-text-height": ("مقياس الطباعة وارتفاع النص: جدول عملي للوحات المعمارية",
  "ارتفاعات نص الموديل لمقاييس طباعة شائعة، وكيفية حسابها لأي مقياس، وكيف يغيّر الشرح الـAnnotative الحساب.",
  [("المعادلة الوحيدة التي تحتاجها", "ارتفاع نص الموديل يساوي ارتفاع نص الورق مضروباً في مقام المقياس. لنص 3 مم على الورق: عند 1:50 تحتاج 0.15 م في الموديل، وعند 1:100 تحتاج 0.30 م، وعند 1:200 تحتاج 0.60 م. المعادلة نفسها تنطبق على نص الأبعاد وتسميات الغرف والملاحظات — يتغير ارتفاع الورق فقط حسب الأهمية: العناوين أكبر والملاحظات أصغر."),
   ("جدول عملي", "لنص ورق 2.5 مم، ارتفاعات الموديل 0.125 م عند 1:50 و0.25 م عند 1:100 و0.50 م عند 1:200. ولعناوين 3.5 مم هي 0.175 م و0.35 م و0.70 م. اطبع لوحة اختبار بنسبة 100 بالمئة وقِس النص بمسطرة؛ الشاشات تكذب بشأن الحجم والورق لا يكذب."),
   ("عندما يحمل مخطط واحد مقاييس عدة", "تفاصيل عند 1:20 ومخططات عند 1:100 في الملف نفسه تحتاج ارتفاعات موديل مختلفة. إما استخدم ستايلات أبعاد منفصلة لكل مقياس، أو ضع الأبعاد في فضاء الورق، أو استخدم نصاً وأبعاداً Annotative تخزن ارتفاع الورق وتقيس نفسها لكل إطار عرض. العناصر الـAnnotative أنيقة لكن يجب إدارتها: بعد بمقياس شرح خاطئ لن يظهر ببساطة في ذلك الإطار."),
   ("إصلاح لوحة تطبع صغيرة جداً", "إن طبع مخطط منجز بأبعاد غير مقروءة فلا تعد رسمها. حدّد المخطط، خذ أبعاده فقط، وطبّق معامل مقياس عاماً يساوي نسبة الارتفاع الذي تحتاجه إلى الارتفاع الموجود. هذا بالضبط عمل DimMaster، ويترك كل عنصر آخر دون مساس.")]),
 "blocks-library-guide": ("بناء مكتبة بلوكات أوتوكاد نظيفة تبقى منظمة",
  "الوحدات وانضباط طبقة صفر والتسمية والخصائص وأوراق المعاينة: كيفية بناء مكتبة بلوكات يستخدمها مكتبك كله دون مفاجآت.",
  [("الوحدات أولاً دائماً", "قرر أن الوحدة الواحدة تساوي متراً واحداً واضبط وحدات البلوك وفقاً لذلك. معظم آلام مكتبات البلوكات يأتي من خلط بلوكات بالمليمتر في مخططات بالمتر، فيُدرج باب أكبر ألف مرة. مكتبة مرسومة بالمتر تُدرج في مخطط بالمتر لا تحتاج أي تفكير في المقياس."),
   ("ارسم على طبقة صفر واللون ByLayer", "الهندسة داخل البلوك يجب أن تجلس على طبقة صفر بلون ونوع خط مضبوطين على ByLayer. عندها يأخذ البلوك طبقة الإدراج، فتأخذ الأبواب لون طبقة الأبواب وسماكتها تلقائياً. البلوكات المرسومة على طبقات مسماة تجرّ تلك الطبقات إلى كل مخطط يستخدمها."),
   ("أسماء ترتب نفسها", "سمِّ البلوكات بالفئة والمقاس: DOOR-80 وDOOR-100 وWINDOW-120 وWC-WALLHUNG. مرتبة أبجدياً تُقرأ المكتبة ككتالوج، وأدوات العدّ تعرض كميات تستطيع جدولتها مباشرة. تجنب أسماء مثل block1 أو New Block (2) — لا تُعدّ ولا تُبحث."),
   ("الخصائص لكل ما تجدوله", "فقاعات المحاور وبطاقات الأبواب وتسميات الغرف يجب أن تحمل خصائص Attributes، فتكون القيمة بيانات لا نصاً سائباً. بيانات الخصائص تُعدّ وتُستخرج وتُفحص؛ النص السائب يُقرأ بالعين فقط."),
   ("ورقة معاينة لكل فئة", "أدرج كل بلوك مرة في شبكة مسماة داخل ملف المكتبة. من يفتح الملف يرى بالضبط ما فيه قبل إدراج أي شيء، والورقة نفسها تصبح صورة الكتالوج. كل حزم بلوكات CAD Lisp تُشحن بهذه الطريقة.")]),
 "layer-standards": ("معايير الطبقات للمخططات المعمارية: نظام بسيط يعمل",
  "نظام تسمية طبقات عملي حسب التخصص والعنصر، وتسلسل الألوان وسماكات الخطوط، وكيفية تنظيف مخطط نما دون نظام.",
  [("سمِّ بالتخصص والعنصر", "اسم الطبقة يجب أن يجيب عن سؤالين: لمن هي، وما هي؟ WALL وDOOR وWINDOW وDIMENSION وTEXT وGRID وFURNITURE تغطي معظم المخططات المعمارية. أضف بادئة عندما تشترك التخصصات في ملف. المهم ليس الأسماء بالضبط بل أن يستخدم كل مشروع الأسماء نفسها، فتعمل القوالب والبلوكات والروتينات في كل مكان."),
   ("اللون سماكة خط متنكرة", "مع ستايل طباعة CTB يقرر لون الطبقة سماكة الخط المطبوع. ابنِ تسلسلاً: الجدران المقطوعة الأثقل، الأبواب والنوافذ متوسطة، الأبعاد والنص خفيفة، التهشير الأخف. إن طبع كل شيء بسماكة واحدة قُرئ المخطط مسطحاً مهما أُحسن رسمه."),
   ("طبقة صفر ليست خزانة ملفات", "الهندسة المتروكة على طبقة صفر لا تُعزل ولا تُجمَّد لكل إطار عرض ولا تُعدّ بالتخصص. في المخططات الموروثة شائع أن تجد معظم المخطط على طبقة صفر؛ نقل الجدران والأبواب والأبعاد إلى طبقاتها أعلى تنظيف قيمة يمكنك فعله، ويجعل كل عملية لاحقة — عزلاً وعدّاً وطباعة — موثوقة."),
   ("نظّف على دفعات وبتأكيد", "نظّف مخططاً بهذا الترتيب: احذف التعريفات غير المستخدمة، أصلح هندسة طبقة صفر، وحّد الطبقات مكررة المعنى، أزل الخطوط المكررة تماماً، ثم افحص الأبعاد بحثاً عن تجاوزات نص يدوية. كل دفعة يجب أن تبلّغ عما ستغيره وتسأل قبل الحذف. تنظيف يحذف بصمت أسوأ من الفوضى التي يصلحها.")]),
 "clean-dwg-checklist": ("قائمة فحص DWG قبل التسليم: 12 فحصاً قبل إرسال مخطط",
  "التكرارات والبوليلاينات المفتوحة والأبعاد المعدّلة وطبقة صفر والوحدات والتنظيف والتدقيق ومعاينة الطباعة — الفحوصات التي تحمي سمعتك لدى العملاء.",
  [("فحوصات الهندسة", "شغّل AUDIT وأصلح ما يبلّغ عنه. ابحث عن خطوط مكررة تماماً مكدسة فوق بعضها — تطبع أغمق وتفسد الكميات. تحقق أن حدود الغرف بوليلاينات مغلقة إن قيست المساحات منها، وأنه لا شيء مهم يجلس على طبقة صفر أو طبقة Defpoints غير الطابعة."),
   ("فحوصات الأبعاد", "ابحث عن أبعاد كُتب نصها يدوياً بدل إظهار القيمة المقاسة. التجاوز اليدوي ينجو من كل تعديل لاحق ويصبح كذبة بصمت. إما أعده للقيمة الحقيقية أو تأكد أن التصميم ما زال يطابقه. تحقق أن سلاسل الأبعاد تجمع إلى البعد الكلي."),
   ("نظافة الملف", "أكد أن الوحدات بالمتر ومقياس الإدراج مضبوط، واحذف البلوكات والطبقات والستايلات غير المستخدمة، وأزل هندسة متبقية من مشاريع أخرى نُسخت صدفة. تحقق أن المخطط يفتح دون خطوط أو مراجع خارجية أو صور مفقودة على جهاز ليس جهازك."),
   ("معاينة الطباعة هي الاختبار الحقيقي", "عاين كل لوحة بمقاسها النهائي. اقرأ أصغر نص، تحقق من تسلسل سماكات الخطوط، أكد بيانات جدول العنوان والتاريخ والمراجعة حديثة، وتأكد أن لا شيء مقصوص بحافة اللوحة. العميل يحكم على PDF لا على فضاء الموديل."),
   ("احتفظ بالملف الأصلي صادقاً", "أرسل DWG فقط عندما يقول الاتفاق ذلك، واحتفظ بنسخة أرشيف لم تُمسّ لما أُرسل بالضبط مع تاريخه. عندما يعود سؤال بعد أشهر، ذلك الأرشيف دليلك.")]),
}

# Arabic static pages: path -> (title, desc, content_html with {pre} placeholder)
AR_PAGES = [
 ("/about/", "من نحن — CAD Lisp", "ما هو CAD Lisp ومن يخدمه وكيف تُصنع وتُفحص ليسباته وبلوكاته ومخططاته الأصلية.",
  """<h1>من نحن — CAD Lisp</h1>
<p>CAD Lisp متجر متخصص للمهندسين والمعماريين ورسامي الكاد الذين يعملون ببرنامج أوتوكاد. ينشر ليسبات AutoLISP أصلية ومكتبات بلوكات نظيفة بالمتر ومخططات قابلة للتعديل، في أقسام مجانية ومدفوعة، مع شروحات عملية مكتوبة من عمل مشاريع حقيقي.</p>
<p>كل روتين هنا مكتوب لمشكلة رسم حقيقية — التحكم في الأبعاد، العدّ، انضباط الطبقات، تنظيف النصوص، فحص الكميات — ومبني على قواعد سلامة احترافية: لا تُمسّ إلا العناصر التي تحددها، والإجراءات المدمرة تسأل تأكيداً، والعمل مجمع في خطوة UNDO واحدة، وملفك لا يُحفظ تلقائياً أبداً. مكتبات البلوكات مرسومة بالمتر بطبقات متسقة، والمخططات ملفات قابلة للتعديل بأبعاد نظيفة لا صور مقفلة.</p>
<p>ينمو CAD Lisp كل أسبوع: روتينات مجانية جديدة وحزم مدفوعة أكبر وشروحات جديدة. إن كانت لديك مهمة أوتوكاد متكررة تأكل ساعاتك، أخبرنا عبر صفحة الاتصال — قد تصبح الروتين التالي.</p>"""),
 ("/contact/", "اتصل بـCAD Lisp", "تواصل مع CAD Lisp لدعم المنتجات وطلبات الليسبات المخصصة وطلبات المخططات وأسئلة الترخيص.",
  """<h1>اتصل بـCAD Lisp</h1>
<p>أسئلة عن منتج أو طلب ليسب مخصص أو طلب مخطط أو ترخيص؟ أرسل النموذج أدناه وسنرد بالبريد الإلكتروني. لدعم المنتجات اذكر اسم المنتج وإصدار أوتوكاد لديك وما حدث خطوة بخطوة.</p>
<form class="order" name="contact" method="POST" data-netlify="true" action="{pre}/thanks/">
<input type="hidden" name="form-name" value="contact">
<label>اسمك<input name="name" required></label>
<label>البريد الإلكتروني<input type="email" name="email" required></label>
<label>الموضوع<input name="subject" required></label>
<label>الرسالة<textarea name="message" rows="6" required></textarea></label>
<button class="btn blue" type="submit">إرسال الرسالة</button></form>"""),
 ("/faq/", "الأسئلة الشائعة", "كيف تعمل التنزيلات والطلبات المدفوعة والترخيص والتوافق والدعم في CAD Lisp.",
  """<h1>الأسئلة الشائعة</h1>
<h2>هل الملفات المجانية مجانية فعلاً؟</h2><p>نعم. الروتينات والبلوكات والمخططات النموذجية المجانية تُنزَّل مباشرة من صفحات منتجاتها دون حساب ودون خطوات فتح. مرخصة للاستخدام في عملك وعمل عملائك؛ لا يجوز إعادة بيع الملفات نفسها أو إعادة رفعها.</p>
<h2>كيف تعمل الطلبات المدفوعة؟</h2><p>أضف العناصر المدفوعة إلى السلة وأرسل نموذج الطلب. نؤكد التوفر والسعر النهائي ومدة التسليم بالبريد قبل أي دفع. ثم تُسلَّم الملفات الرقمية بالبريد مع شروط الترخيص. المنتجات المعلنة قيد الإعداد لقائمة الانتظار فقط؛ لا يُؤخذ دفع عنها الآن.</p>
<h2>ما إصدارات أوتوكاد المدعومة؟</h2><p>روتينات الليسب تحتاج برنامج أوتوكاد بدعم AutoLISP على ويندوز (أوتوكاد الكامل، وأوتوكاد LT من إصدار 2024). ملفات DXF للبلوكات والمخططات تفتح في معظم برامج الكاد. كل صفحة منتج تذكر أمره وصيغته.</p>
<h2>هل المخططات جاهزة للتنفيذ؟</h2><p>لا. المخططات موارد تصميم قابلة للتعديل. الأساسات والإنشاء والخدمات والتراخيص والامتثال للأكواد المحلية يجب أن يصممها ويعتمدها مهندس مرخص في بلدك قبل التنفيذ.</p>
<h2>هل تكتبون روتيناً مخصصاً لمكتبي؟</h2><p>نعم — صِف المهمة المتكررة عبر صفحة الاتصال، مع مخطط نموذجي إن أمكن، وسنرد بالإمكانية والسعر والمدة.</p>"""),
 ("/privacy-policy/", "سياسة الخصوصية", "كيف يتعامل CAD Lisp مع بيانات الاتصال والطلبات وملفات تعريف الارتباط وإعلانات Google AdSense وخيارات إلغاء الاشتراك.",
  """<h1>سياسة الخصوصية</h1>
<p>آخر تحديث: """ + TODAY + """</p>
<h2>البيانات التي نجمعها</h2><p>CAD Lisp موقع ثابت. نجمع فقط ما ترسله عبر نموذجي الاتصال والطلب: اسمك وبريدك الإلكتروني وتفاصيل الطلب ورسالتك. تُعالج إرسالات النماذج بواسطة مزود الاستضافة (Netlify) وتُستخدم فقط للرد وتأكيد الطلبات وتسليم المنتجات. لا نبيع البيانات الشخصية.</p>
<h2>ملفات تعريف الارتباط والإعلان</h2><p>يستخدم بائعون خارجيون، ومنهم Google، ملفات تعريف الارتباط لعرض إعلانات بناء على زيارات المستخدم السابقة لهذا الموقع ومواقع أخرى. استخدام Google لملفات تعريف ارتباط الإعلان يتيح لها ولشركائها عرض إعلانات بناء على زياراتك لهذا الموقع و/أو مواقع أخرى على الإنترنت. يمكنك إلغاء الاشتراك في الإعلان المخصص بزيارة إعدادات إعلانات Google (adssettings.google.com). يمكنك أيضاً التحكم في ملفات تعريف الارتباط من إعدادات متصفحك؛ تعطيلها قد يؤثر في تخزين السلة الذي يستخدم التخزين المحلي لمتصفحك على جهازك فقط.</p>
<h2>التحليلات والسجلات</h2><p>قد يحتفظ مزود الاستضافة بسجلات خادم قياسية (عنوان IP ونوع المتصفح والصفحات المطلوبة) للأمان والتشغيل. نستخدم معلومات مجمعة لفهم الموارد المفيدة.</p>
<h2>حقوقك</h2><p>يمكنك طلب تصحيح أو حذف البيانات الشخصية التي أرسلتها بالكتابة عبر صفحة الاتصال. نرد خلال مدة معقولة.</p>"""),
 ("/terms/", "شروط الاستخدام", "شروط استخدام CAD Lisp وتنزيلاته وطلباته المدفوعة وموارد التصميم.",
  """<h1>شروط الاستخدام</h1>
<p>باستخدامك CAD Lisp توافق على هذه الشروط. المنتجات ملفات رقمية وموارد تصميم تُقدَّم بموجب ترخيص CAD Lisp. الملفات المجانية والمدفوعة يجوز استخدامها في مخططاتك ومخططات عملائك؛ الملفات نفسها لا يجوز إعادة بيعها أو توزيعها أو إعادة رفعها أو حزمها في منتجات أخرى.</p>
<p>روتينات البرمجيات تُقدَّم كما هي. اختبرها على نسخة من مخطط قبل استخدام الإنتاج واحتفظ بنسخك الاحتياطية؛ إلى أقصى حد يسمح به القانون، لا يتحمل CAD Lisp مسؤولية فقدان البيانات الناشئ عن استخدام الملفات. المخططات ليست مستندات تنفيذ معتمدة للموقع: التصميم الإنشائي والخدمات والتراخيص والامتثال للأكواد تبقى مسؤولية مهندس مرخص في منطقتك.</p>
<p>الأسعار بالدولار الأمريكي. الطلبات المدفوعة تُؤكَّد بالبريد بالسعر النهائي وتفاصيل التسليم قبل الدفع. قد نحدّث هذه الشروط؛ النسخة على هذه الصفحة هي السارية.</p>"""),
 ("/refund-policy/", "سياسة الاسترداد", "الاسترداد للتنزيلات الرقمية والمنتجات المدفوعة وخدمات التصميم في CAD Lisp.",
  """<h1>سياسة الاسترداد</h1>
<p>المنتجات المجانية بلا مقابل وبالتالي بلا استرداد. للملفات الرقمية المدفوعة، إن كان ملف معيباً أو لا يفتح أو لا يطابق وصف منتجه جوهرياً، تواصل معنا خلال 14 يوماً من التسليم وسنصلحه أو نستبدله أو نسترد قيمته. لأن الملفات الرقمية لا تُرجَع، لا يُعرض الاسترداد لتغيير الرأي بعد تسليم وتنزيل ناجحين.</p>
<p>لخدمة تصميم المخطط المخصص، تغطي الدفعة عمل التصميم الذي بدأ؛ إن تعذر علينا تسليم النطاق المتفق عليه يُسترد الجزء غير المسلَّم. طلبات قائمة الانتظار بلا دفع ويمكن سحبها في أي وقت.</p>"""),
 ("/license/", "الترخيص", "ترخيص CAD Lisp للروتينات والبلوكات والمخططات المجانية والمدفوعة.",
  """<h1>ترخيص CAD Lisp</h1>
<p>عند تنزيل أو شراء منتج CAD Lisp تحصل على ترخيص غير حصري، لا ملكية حقوق النشر.</p>
<ul class="feat">
<li>يجوز استخدام الروتينات والبلوكات والمخططات في مخططاتك ومخططات مشاريع عملائك، بما فيها العمل التجاري.</li>
<li>يجوز تعديل الملفات لمشاريعك الخاصة.</li>
<li>لا يجوز إعادة بيع الملفات الأصلية أو توزيعها أو إعادة رفعها أو مشاركتها أو حزمها، مجانية كانت أو مدفوعة، معدّلة أو لا.</li>
<li>مجاني لا يعني ملكاً عاماً؛ حدود إعادة التوزيع نفسها تنطبق.</li>
<li>المخططات يجب أن يراجعها ويكيّفها مهندس مرخص وفق أكواد منطقتك قبل التنفيذ.</li>
</ul>"""),
 ("/dmca/", "حقوق النشر وDMCA", "كيفية الإبلاغ عن مخاوف حقوق النشر بشأن محتوى على CAD Lisp.",
  """<h1>حقوق النشر / DMCA</h1>
<p>ينشر CAD Lisp روتينات وبلوكات ومخططات أصلية. إن اعتقدت أن محتوى على هذا الموقع ينتهك حقوق نشرك، أرسل إشعاراً عبر صفحة الاتصال يحدد العمل والرابط الدقيق وبيانات اتصالك وبياناً بأنك صاحب الحقوق أو مخول للتصرف عنه. نراجع الإشعارات فوراً ونزيل المادة المنتهكة حيث يثبت الادعاء.</p>"""),
 ("/thanks/", "شكراً لك", "استُلمت رسالتك أو طلبك في CAD Lisp.",
  """<h1>شكراً لك</h1><p>استُلمت رسالتك. نرد بالبريد الإلكتروني، عادة خلال يومي عمل. في الأثناء تصفح <a href="{pre}/lisp/free/">الليسبات المجانية</a> أو <a href="{pre}/blog/">الشروحات</a>.</p>"""),
]

import zipfile

def readme_text(p):
    src = os.path.basename(p["file"])
    return f"""CAD Lisp — {p['name']}
{'=' * 60}
Command / format : {p.get('command','')}
Version          : {p.get('version','')}
File in this ZIP : {src}
Website          : {BASE}/product/{p['slug']}/

WHAT IT DOES
{p['short']}

HOW TO USE IT
{p['usage']}

INSTALL (LISP routines)
1. Extract this ZIP to a permanent folder, e.g. C:\\CADLisp\\.
2. In AutoCAD software type APPLOAD, select the .lsp file, click Load.
3. Type the command shown above on the command line.
4. Optional: in APPLOAD, Startup Suite > Contents > Add, select the same
   .lsp file so it loads with every drawing. Do not move the file afterwards.
DXF files: open the .dxf, or insert its blocks with INSERT / DesignCenter
(Ctrl+2). Units are metres (1 unit = 1 metre) where applicable.

LICENSE
Free CAD Lisp product. Use it in your own and client drawings, including
commercial work. Do not resell, redistribute, re-upload, share or bundle
the file itself. Free does not mean public domain. Test on a copy of a
drawing before production use and keep your own backups. Plans are design
resources, not construction documents; have work reviewed by a licensed
engineer under your local codes.

AutoCAD is a registered trademark or trademark of Autodesk, Inc., and/or
its subsidiaries and/or affiliates in the USA and/or other countries.
CAD Lisp is not affiliated with, authorized by, endorsed by, or sponsored
by Autodesk, Inc.

{'=' * 60}
CAD Lisp — {AR_PRODUCTS[p['slug']][0]}
الأمر / الصيغة: {p.get('command','')}
الإصدار: {p.get('version','')}
الملف في هذه الحزمة: {src}
الموقع: {BASE}/ar/product/{p['slug']}/

ماذا يفعل
{p['ar']}

طريقة الاستخدام
{AR_PRODUCTS[p['slug']][2]}

التثبيت (روتينات الليسب)
1. فك ضغط هذه الحزمة ZIP في مجلد دائم، مثل C:\\CADLisp\\.
2. في برنامج أوتوكاد اكتب APPLOAD وحدّد ملف .lsp واضغط Load.
3. اكتب الأمر الموضح أعلاه في سطر الأوامر.
4. اختياري: في APPLOAD ثم Startup Suite ثم Contents ثم Add حدّد ملف
   .lsp نفسه ليُحمَّل مع كل ملف. لا تنقل الملف بعد ذلك.
ملفات DXF: افتح ملف .dxf أو أدرج بلوكاته بـINSERT أو DesignCenter
(Ctrl+2). الوحدات بالمتر (وحدة واحدة = متر واحد) حيث ينطبق.

الترخيص
منتج CAD Lisp مجاني. استخدمه في مخططاتك ومخططات عملائك بما فيها العمل
التجاري. لا تعيد بيع الملف نفسه أو توزيعه أو إعادة رفعه أو مشاركته أو
حزمه. مجاني لا يعني ملكاً عاماً. اختبر على نسخة من مخطط قبل استخدام
الإنتاج واحتفظ بنسخك الاحتياطية. المخططات موارد تصميم وليست مستندات
تنفيذ؛ راجع العمل لدى مهندس مرخص وفق أكواد منطقتك.

AutoCAD علامة تجارية مسجلة لشركة Autodesk, Inc. و/أو شركاتها التابعة.
موقع CAD Lisp غير تابع لشركة Autodesk, Inc. وغير معتمد أو مؤيد منها.
"""

ZIPS = []
def make_zips():
    for p in PRODUCTS:
        if p["tier"] != "free" or not p.get("file"):
            continue
        src = os.path.join(ROOT, p["file"])
        zname = f"downloads/{p['slug']}.zip"
        zpath = os.path.join(ROOT, zname)
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(src, arcname=os.path.basename(p["file"]))
            z.writestr("README.txt", readme_text(p))
        p["zip"] = zname
        ZIPS.append((zname, os.path.getsize(zpath)))


BLOCK_CATS = {'furniture': ('Furniture', 'أثاث'), 'bathroom': ('Bathroom', 'حمامات'), 'kitchen': ('Kitchen', 'مطابخ'), 'doors-windows': ('Doors & Windows', 'أبواب ونوافذ'), 'vehicles': ('Vehicles', 'مركبات'), 'vegetation': ('Vegetation & Landscaping', 'نباتات وتنسيق مواقع'), 'electrical': ('Electrical', 'كهرباء'), 'structural': ('Structural & Details', 'إنشائي وتفاصيل'), 'people': ('People', 'أشخاص'), 'office': ('Office', 'مكاتب'), 'bedroom': ('Bedroom', 'غرف نوم'), 'dining': ('Dining', 'طعام'), 'symbols': ('Symbols & Annotation', 'رموز وتعليقات'), 'stairs': ('Stairs & Railings', 'سلالم ودرابزين'), 'plans': ('Plans & Projects', 'مخططات ومشاريع'), 'other': ('Other Blocks', 'بلوكات أخرى')}
BLOCKS_LIB = [{'name': 'A cross section of a shower base', 'cat': 'bathroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-cross-section-of-a-shower-base/', 'fmt': 'DWG'}, {'name': 'A Dynamic Block of a Shower', 'cat': 'bathroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-dynamic-block-of-a-shower/', 'fmt': 'DWG'}, {'name': 'A Dynamic Block of a WC', 'cat': 'bathroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-dynamic-block-of-a-wc/', 'fmt': 'DWG'}, {'name': 'A side view of a shower base', 'cat': 'bathroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-side-view-of-a-shower-base/', 'fmt': 'DWG'}, {'name': 'Baby Bath in Tiled Surround - Elevation', 'cat': 'bathroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/baby-bath/', 'fmt': 'DWG'}, {'name': 'Basin - Side View', 'cat': 'bathroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/basin-side-view/', 'fmt': 'DWG'}, {'name': 'Kitchen Sink Plans', 'cat': 'kitchen', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/kitchen-sink-plans/', 'fmt': 'DWG'}, {'name': 'Kitchen Sinks', 'cat': 'kitchen', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/kitchen-sinks/', 'fmt': 'DWG'}, {'name': 'Kitchen Taps', 'cat': 'kitchen', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/kitchen-taps/', 'fmt': 'DWG'}, {'name': '2ft Single & Double Swing Doors in Plan View', 'cat': 'doors-windows', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/2ft-single-and-double-swing-doors-plan-view/', 'fmt': 'DWG'}, {'name': '3ft Single & Double Swing Doors in Plan View', 'cat': 'doors-windows', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/3ft-single-and-double-swing-doors-plan-view/', 'fmt': 'DWG'}, {'name': '600 Wide Swing Door - Left Hand', 'cat': 'doors-windows', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/600-wide-swing-door/', 'fmt': 'DWG'}, {'name': '600 Wide Swing Door - Right Hand', 'cat': 'doors-windows', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/600-wide-swing-door-2/', 'fmt': 'DWG'}, {'name': '800 wide swing door', 'cat': 'doors-windows', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/800-wide-swing-door/', 'fmt': 'DWG'}, {'name': '800mm wide swing door', 'cat': 'doors-windows', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/800mm-wide-swing-door/', 'fmt': 'DWG'}, {'name': '1 Seater Lounge', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/1-seater-lounge/', 'fmt': 'DWG'}, {'name': '12-Seat Conference Table - Plan, Elevation and Section', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/12-seat-conference-table-plan-elevation-and-section/', 'fmt': 'DWG'}, {'name': '2 seater lounge', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/2-seater-lounge/', 'fmt': 'DWG'}, {'name': '3 seater lounge', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/3-seater-lounge/', 'fmt': 'DWG'}, {'name': '7 Seat Corner Sofa - Plan View', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/7-seat-corner-sofa-plan-view/', 'fmt': 'DWG'}, {'name': '8-Ball Table in Plan View', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/8-ball-table-in-plan-view/', 'fmt': 'DWG'}, {'name': '3 Seat Sofa with Two Armchairs - Plan View', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/3-seat-sofa-with-two-armchairs-plan-view/', 'fmt': 'DWG'}, {'name': 'Bar Stool with Arched Back - Plan View', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bar-stool-with-arched-back-plan-view/', 'fmt': 'DWG'}, {'name': 'Bar Stool with Curved Backrest - Plan View', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bar-stool-with-curved-backrest-plan-view/', 'fmt': 'DWG'}, {'name': 'Bar Stool with Footrest - Side Elevation', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bar-stool-with-footrest-side-elevation/', 'fmt': 'DWG'}, {'name': 'Bar Stool with High Backrest - Side Elevation', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bar-stool-with-high-backrest-side-elevation/', 'fmt': 'DWG'}, {'name': 'Bar Stool with Padded Seat - Front Elevation', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bar-stool-with-padded-seat-front-elevation/', 'fmt': 'DWG'}, {'name': '1200 x 600 Workstation - Plan View', 'cat': 'office', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/1200-x-600-workstation-plan-view/', 'fmt': 'DWG'}, {'name': 'Consulting Room Desk and Chairs - Plan View', 'cat': 'office', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/consulting-room-desk-and-chairs-plan-view/', 'fmt': 'DWG'}, {'name': 'Office Corner Desk', 'cat': 'office', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/office-corner-desk/', 'fmt': 'DWG'}, {'name': 'Office Workstation Elevation with Screens', 'cat': 'office', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/office-workstation-elevation-with-screens/', 'fmt': 'DWG'}, {'name': 'Open Plan Office Desks - Plan View', 'cat': 'office', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/open-plan-office-desks-plan-view/', 'fmt': 'DWG'}, {'name': 'Reception Desk Plan 01', 'cat': 'office', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/reception-desk-plan-01/', 'fmt': 'DWG'}, {'name': '1800 x 2000 Bed Layout', 'cat': 'bedroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/1800-x-2000-bed-layout/', 'fmt': 'DWG'}, {'name': 'Bed and Side Tables with Table Lamps - End Elevation', 'cat': 'bedroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bed-and-side-tables-with-table-lamps-end-elevation/', 'fmt': 'DWG'}, {'name': 'Bed Plans', 'cat': 'bedroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bed-plans/', 'fmt': 'DWG'}, {'name': 'Bedroom Furniture - Plan', 'cat': 'bedroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bedroom-furniture-plan/', 'fmt': 'DWG'}, {'name': 'Double Bed - Plan', 'cat': 'bedroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/double-bed-plan/', 'fmt': 'DWG'}, {'name': 'Double Bed with Pillows and Throw - Plan View', 'cat': 'bedroom', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/double-bed-with-pillows-and-throw-plan-view/', 'fmt': 'DWG'}, {'name': 'Bar Counter with Stools - Front Elevation', 'cat': 'dining', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bar-counter-with-stools-front-elevation/', 'fmt': 'DWG'}, {'name': 'Bar Table with Two Chairs - Plan View', 'cat': 'dining', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bar-table-with-two-chairs-plan-view/', 'fmt': 'DWG'}, {'name': 'Curved Bar Counter with Round Tables', 'cat': 'dining', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/curved-bar-counter-with-round-tables/', 'fmt': 'DWG'}, {'name': 'Curved Bar Counter with Stools - Plan View', 'cat': 'dining', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/curved-bar-counter-with-stools-plan-view/', 'fmt': 'DWG'}, {'name': 'Curved Booth Seating with Table - Plan View', 'cat': 'dining', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/curved-booth-seating-plan-view/', 'fmt': 'DWG'}, {'name': 'Dining Set', 'cat': 'dining', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/dining-set/', 'fmt': 'DWG'}, {'name': 'Accessible Parking Bay with Car and Wheelchair User - Plan View', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/accessible-parking-bay-with-car-and-wheelchair-user-plan-view/', 'fmt': 'DWG'}, {'name': 'Angular Sedan with Boot Panel - Plan View', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/angular-sedan-with-boot-panel-plan-view/', 'fmt': 'DWG'}, {'name': 'Aston Martin DB9', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/aston-martin-db9/', 'fmt': 'DWG'}, {'name': 'Audi - Plan View', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/audi-plan-view/', 'fmt': 'DWG'}, {'name': 'Audi A3 (2008) Three-Door - Side and Plan Views', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/audi-a3-2008-three-door-side-and-plan-views/', 'fmt': 'DWG'}, {'name': 'Audi A4 Avant Estate - Side and Plan Views', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/audi-a4-avant-estate-side-and-plan-views/', 'fmt': 'DWG'}, {'name': 'Bus Front View', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bus-front-view/', 'fmt': 'DWG'}, {'name': 'Bus Plan View', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bus-plan-view/', 'fmt': 'DWG'}, {'name': 'Bus Side View', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bus-side-view/', 'fmt': 'DWG'}, {'name': 'City Bus - Front Elevation', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/city-bus-front-elevation/', 'fmt': 'DWG'}, {'name': 'City Bus - Front Elevation with Route 15 Sign', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/city-bus-front-elevation-with-route-15-sign/', 'fmt': 'DWG'}, {'name': 'City Bus - Plan View', 'cat': 'vehicles', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/city-bus-plan-view/', 'fmt': 'DWG'}, {'name': '2D electrical symbols - File 1', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/2d-electrical-symbols-file-1/', 'fmt': 'DWG'}, {'name': '2D electrical symbols - File 10', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/2d-electrical-symbols-file-10/', 'fmt': 'DWG'}, {'name': '2D electrical symbols - File 11', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/2d-electrical-symbols-file-11/', 'fmt': 'DWG'}, {'name': '2D electrical symbols - File 12', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/2d-electrical-symbols-file-12/', 'fmt': 'DWG'}, {'name': '2D electrical symbols - File 13', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/2d-electrical-symbols-file-13/', 'fmt': 'DWG'}, {'name': '2D electrical symbols - File 14', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/2d-electrical-symbols-file-14/', 'fmt': 'DWG'}, {'name': 'CCTV Dome Camera on Wall Bracket - Side Elevation', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/cctv-dome-camera-on-wall-bracket-side-elevation/', 'fmt': 'DWG'}, {'name': 'Cisco IE-3000-8TC Industrial Ethernet Switch - Front Elevation', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/cisco-ie-3000-8tc-industrial-ethernet-switch-front-elevation/', 'fmt': 'DWG'}, {'name': 'Coiled Extension Cord', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/coiled-extension-cord/', 'fmt': 'DWG'}, {'name': 'Computer Peripherals', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/computer-peripherals/', 'fmt': 'DWG'}, {'name': 'Computers and Peripherals', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/computers-and-peripherals/', 'fmt': 'DWG'}, {'name': 'Desktop Computer and Monitor - Side View', 'cat': 'electrical', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/desktop-computer-and-monitor-side-view/', 'fmt': 'DWG'}, {'name': 'Arborvitae Tree - Elevation and Plan', 'cat': 'vegetation', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/arborvitae-tree-elevation-and-plan/', 'fmt': 'DWG'}, {'name': 'Balled and Burlapped Deciduous Tree Planting Detail', 'cat': 'vegetation', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/balled-and-burlapped-deciduous-tree-planting-detail/', 'fmt': 'DWG'}, {'name': 'Bare Branch Tree - Plan View', 'cat': 'vegetation', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bare-branch-tree-plan-view/', 'fmt': 'DWG'}, {'name': 'Bare Branch Tree Plan with Radiating Limbs and Solid Trunk', 'cat': 'vegetation', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bare-branch-tree-plan-with-radiating-limbs-and-solid-trunk/', 'fmt': 'DWG'}, {'name': 'Branching Tree in Plan View', 'cat': 'vegetation', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/branching-tree-in-plan-view/', 'fmt': 'DWG'}, {'name': 'Broad-Leaf Foliage Plant - Plan View', 'cat': 'vegetation', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/broad-leaf-foliage-plant-plan-view/', 'fmt': 'DWG'}, {'name': 'N12 - N28 Reinforcing Bar', 'cat': 'structural', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/n12-n28-reinforcing-bar/', 'fmt': 'DWG'}, {'name': 'Pile Cap Footing Detail on Four Piles', 'cat': 'structural', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/pile-cap-footing-detail-on-four-piles/', 'fmt': 'DWG'}, {'name': 'Pile Cap Footing Detail on Seven Piles', 'cat': 'structural', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/pile-cap-footing-detail-on-seven-piles/', 'fmt': 'DWG'}, {'name': 'Reinforcing Bar Hook Details - 90 and 180 Degree Hooks with Table', 'cat': 'structural', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/reinforcing-bar-hook-details-90-and-180-degree-hooks-with-table/', 'fmt': 'DWG'}, {'name': 'Trench Mesh Reinforcement', 'cat': 'structural', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/trench-mesh-reinforcement/', 'fmt': 'DWG'}, {'name': 'Corinth Style Column', 'cat': 'structural', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/corinth-style-column/', 'fmt': 'DWG'}, {'name': 'Greco-Roman Column Collection - Elevations', 'cat': 'structural', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/greco-roman-column-collection-elevations/', 'fmt': 'DWG'}, {'name': 'Ionic column', 'cat': 'structural', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/ionic-column/', 'fmt': 'DWG'}, {'name': '18in Single Doors - Left and Right Hand (Plan)', 'cat': 'symbols', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/18in-single-doors-plan/', 'fmt': 'DWG'}, {'name': '4ft Door Blocks - Single and Double (Plan)', 'cat': 'symbols', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/4ft-door-blocks-plan/', 'fmt': 'DWG'}, {'name': '6ft Double Doors (Plan)', 'cat': 'symbols', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/6ft-double-doors-plan/', 'fmt': 'DWG'}, {'name': '5 m Chequered Scale Bar with 1 m Subdivision', 'cat': 'symbols', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/5-m-chequered-scale-bar-with-1-m-subdivision/', 'fmt': 'DWG'}, {'name': 'A Building Grid Layout', 'cat': 'symbols', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-building-grid-layout/', 'fmt': 'DWG'}, {'name': 'A legend of symbols and linework for land survey drawings', 'cat': 'symbols', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-legend-of-symbols-and-linework-for-land-survey-drawings/', 'fmt': 'DWG'}, {'name': 'A person digging', 'cat': 'symbols', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-person-digging/', 'fmt': 'DWG'}, {'name': 'A triangle datum arrow', 'cat': 'symbols', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-triangle-datum-arrow/', 'fmt': 'DWG'}, {'name': 'A1 and A3 Titleblocks - Metric', 'cat': 'symbols', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a1-and-a3-titleblocks-metric/', 'fmt': 'DWG'}, {'name': 'Ironwork balcony', 'cat': 'stairs', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/ironwork-balcony/', 'fmt': 'DWG'}, {'name': 'Three men at a table', 'cat': 'dining', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/three-men-at-a-table/', 'fmt': 'DWG'}, {'name': 'Two men at an outdoor table with umbrella', 'cat': 'dining', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/two-men-at-an-outdoor-table-with-umbrella/', 'fmt': 'DWG'}, {'name': 'Two persons at a table with umbrella', 'cat': 'dining', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/two-persons-at-a-table-with-umbrella/', 'fmt': 'DWG'}, {'name': '1-Tier Metal Locker', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/1-tier-metal-locker/', 'fmt': 'DWG'}, {'name': 'Ankle Boots Pair - Side View', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/ankle-boots-pair-side-view/', 'fmt': 'DWG'}, {'name': 'Backpack with Buckled Flap and Gear Badges - Elevation', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/backpack-with-buckled-flap-and-gear-badges-elevation/', 'fmt': 'DWG'}, {'name': 'Baseball Cap - Side View', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/baseball-cap-side-view/', 'fmt': 'DWG'}, {'name': 'Boat Shoes Pair - Front View', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/boat-shoes-pair-front-view/', 'fmt': 'DWG'}, {'name': 'Bookshelf  - Plan View', 'cat': 'furniture', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/bookshelf-plan-view/', 'fmt': 'DWG'}, {'name': 'A couple with pusher', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-couple-with-pusher/', 'fmt': 'DWG'}, {'name': 'A Family with Toddler and Baby', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-family-with-toddler-and-baby/', 'fmt': 'DWG'}, {'name': 'Couple with Child in Pusher', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/couple-with-child-in-pusher/', 'fmt': 'DWG'}, {'name': 'Couple with Pram', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/couple-with-pram/', 'fmt': 'DWG'}, {'name': 'Elevation View of the Back of a Family', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/elevation-view-of-the-back-of-a-family/', 'fmt': 'DWG'}, {'name': 'Family', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/family/', 'fmt': 'DWG'}, {'name': '2 men - Shadow outline', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/2-men-shadow-outline/', 'fmt': 'DWG'}, {'name': 'A group of women', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-group-of-women/', 'fmt': 'DWG'}, {'name': 'Man and Woman', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/man-and-woman/', 'fmt': 'DWG'}, {'name': 'People - Elevation and Plan Library', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/people-elevation-and-plan-library/', 'fmt': 'DWG'}, {'name': 'People - Type 23', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/people-type-23/', 'fmt': 'DWG'}, {'name': 'Speaker with Podium - Elevation', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/speaker-with-podium/', 'fmt': 'DWG'}, {'name': 'A couple', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-couple/', 'fmt': 'DWG'}, {'name': 'A couple arm in arm', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-couple-arm-in-arm/', 'fmt': 'DWG'}, {'name': 'A couple holding hands', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-couple-holding-hands/', 'fmt': 'DWG'}, {'name': 'A couple walking', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-couple-walking/', 'fmt': 'DWG'}, {'name': 'A dressed up couple', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/a-dressed-up-couple/', 'fmt': 'DWG'}, {'name': 'Couple Walking', 'cat': 'people', 'source': 'blocks.draftsperson.net', 'url': 'https://blocks.draftsperson.net/download/couple-walking/', 'fmt': 'DWG'}, {'name': 'Furnitures CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Vegetation CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Vehicles CAD Blocks Collection', 'cat': 'vehicles', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vehicles-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Kitchen CAD Blocks Collection', 'cat': 'kitchen', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/kitchen-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Bathroom CAD Blocks Collection', 'cat': 'bathroom', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/bathroom-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Office CAD Blocks Collection', 'cat': 'office', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/office-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Gym CAD Blocks Collection', 'cat': 'other', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/gym-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Doors CAD Blocks Collection', 'cat': 'doors-windows', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/doors-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'People CAD Blocks Collection', 'cat': 'people', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/people-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Stairs CAD Blocks Collection', 'cat': 'stairs', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/stairs-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Iron Work CAD Blocks Collection', 'cat': 'structural', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/iron-work-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Signals CAD Blocks Collection', 'cat': 'symbols', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/signals-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Ilumination CAD Blocks Collection', 'cat': 'electrical', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/ilumination-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Other CAD Blocks Collection', 'cat': 'other', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/other-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Furnitures Beds Plan CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-beds-plan.html', 'fmt': 'DWG'}, {'name': 'Furnitures Beds Frontal Elevation CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-beds-frontal-elevation.html', 'fmt': 'DWG'}, {'name': 'Furnitures Beds Side Elevation CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-beds-side-elevation.html', 'fmt': 'DWG'}, {'name': 'Furnitures Sofas Plan CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-sofas-plan.html', 'fmt': 'DWG'}, {'name': 'Furnitures Sofas Elevation CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-sofas-elevation.html', 'fmt': 'DWG'}, {'name': 'Furnitures Chairs Plan CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-chairs-plan.html', 'fmt': 'DWG'}, {'name': 'Furnitures Chairs Elevation CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-chairs-elevation.html', 'fmt': 'DWG'}, {'name': 'Furnitures Armchairs Plan CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-armchairs-plan.html', 'fmt': 'DWG'}, {'name': 'Furnitures Armchairs Elevation CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-armchairs-elevation.html', 'fmt': 'DWG'}, {'name': 'Furnitures Tables CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-tables.html', 'fmt': 'DWG'}, {'name': 'Furnitures Tables Elevation CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-tables-elevation.html', 'fmt': 'DWG'}, {'name': 'Furnitures Sofa Armchairs Elevation Designs CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-sofa-armchairs-elevation-designs.html', 'fmt': 'DWG'}, {'name': 'Furnitures Sofa Armchairs Designs CAD Blocks Collection', 'cat': 'furniture', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/furnitures-cad-blocks-sofa-armchairs-designs.html', 'fmt': 'DWG'}, {'name': 'Auxiliary Furniture CAD Blocks Collection', 'cat': 'other', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/auxiliary-furniture-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Vegetation Trees Plan CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-trees-plan.html', 'fmt': 'DWG'}, {'name': 'Vegetation Color Plan Trees CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-color-plan-trees.html', 'fmt': 'DWG'}, {'name': 'Vegetation Color Elevation Trees CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-color-elevation-trees.html', 'fmt': 'DWG'}, {'name': 'Vegetation Trees Elevation CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-trees-elevation.html', 'fmt': 'DWG'}, {'name': 'Vegetation Trees Elevation 2 CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-trees-elevation-2.html', 'fmt': 'DWG'}, {'name': 'Vegetation Palms Elevation CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-palms-elevation.html', 'fmt': 'DWG'}, {'name': 'Vegetation Simple Trees Elevation CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-simple-trees-elevation.html', 'fmt': 'DWG'}, {'name': 'Vegetation Simple Trees Elevation Color CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-simple-trees-elevation-color.html', 'fmt': 'DWG'}, {'name': 'Vegetation Simple Trees Elevation Grey Color CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-simple-trees-elevation-grey-color.html', 'fmt': 'DWG'}, {'name': 'Vegetation Conifers Elevation CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-conifers-elevation.html', 'fmt': 'DWG'}, {'name': 'Vegetation Deciduous Trees Elevation CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-deciduous-trees-elevation.html', 'fmt': 'DWG'}, {'name': 'Vegetation Plants Elevation CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-plants-elevation.html', 'fmt': 'DWG'}, {'name': 'Vegetation Potted Plants Elevation CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-potted-plants-elevation.html', 'fmt': 'DWG'}, {'name': 'Vegetation Potted Plants Elevation 2 CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-potted-plants-elevation-2.html', 'fmt': 'DWG'}, {'name': 'Vegetation Bushes Elevation CAD Blocks Collection', 'cat': 'vegetation', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vegetation-cad-blocks-bushes-elevation.html', 'fmt': 'DWG'}, {'name': 'Vehicles Cars CAD Blocks Collection', 'cat': 'vehicles', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vehicles-cad-blocks-cars.html', 'fmt': 'DWG'}, {'name': 'Vehicles Cars Elevations Plan CAD Blocks Collection', 'cat': 'vehicles', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vehicles-cad-blocks-cars-elevations-plan.html', 'fmt': 'DWG'}, {'name': 'Vehicles Cars Complete Views CAD Blocks Collection', 'cat': 'vehicles', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vehicles-cad-blocks-cars-complete-views.html', 'fmt': 'DWG'}, {'name': 'Vehicles Cars Elevation CAD Blocks Collection', 'cat': 'vehicles', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vehicles-cad-blocks-cars-elevation.html', 'fmt': 'DWG'}, {'name': 'Vehicles Lorries Buses CAD Blocks Collection', 'cat': 'vehicles', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vehicles-cad-blocks-lorries-buses.html', 'fmt': 'DWG'}, {'name': 'Vehicles Commercial Airplanes CAD Blocks Collection', 'cat': 'vehicles', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vehicles-cad-blocks-commercial-airplanes.html', 'fmt': 'DWG'}, {'name': 'Vehicles Others Airplanes CAD Blocks Collection', 'cat': 'vehicles', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vehicles-cad-blocks-others-airplanes.html', 'fmt': 'DWG'}, {'name': 'Vehicles Construction And Minning Equipment CAD Blocks Collection', 'cat': 'vehicles', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/vehicles-cad-blocks-construction-and-minning-equipment.html', 'fmt': 'DWG'}, {'name': 'Kitchen Kitchen Sink CAD Blocks Collection', 'cat': 'kitchen', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/kitchen-cad-blocks-kitchen-sink.html', 'fmt': 'DWG'}, {'name': 'Kitchen Kitchen Appliances CAD Blocks Collection', 'cat': 'kitchen', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/kitchen-cad-blocks-kitchen-appliances.html', 'fmt': 'DWG'}, {'name': 'Kitchen Rangues CAD Blocks Collection', 'cat': 'kitchen', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/kitchen-cad-blocks-rangues.html', 'fmt': 'DWG'}, {'name': 'Kitchen Rangue Hood CAD Blocks Collection', 'cat': 'kitchen', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/kitchen-cad-blocks-rangue-hood.html', 'fmt': 'DWG'}, {'name': 'Bathroom Wc CAD Blocks Collection', 'cat': 'bathroom', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/bathroom-cad-blocks-WC.html', 'fmt': 'DWG'}, {'name': 'Bathroom Sinks CAD Blocks Collection', 'cat': 'bathroom', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/bathroom-cad-blocks-sinks.html', 'fmt': 'DWG'}, {'name': 'Bathroom Baths CAD Blocks Collection', 'cat': 'bathroom', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/bathroom-cad-blocks-baths.html', 'fmt': 'DWG'}, {'name': 'Bathroom Showers CAD Blocks Collection', 'cat': 'bathroom', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/bathroom-cad-blocks-showers.html', 'fmt': 'DWG'}, {'name': 'Bathroom Urinals CAD Blocks Collection', 'cat': 'bathroom', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/bathroom-cad-blocks-urinals.html', 'fmt': 'DWG'}, {'name': 'Doors Plan CAD Blocks Collection', 'cat': 'doors-windows', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/doors-cad-blocks-plan.html', 'fmt': 'DWG'}, {'name': 'Doors Elevation 01 CAD Blocks Collection', 'cat': 'doors-windows', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/doors-cad-blocks-elevation-01.html', 'fmt': 'DWG'}, {'name': 'Doors Elevation 02 CAD Blocks Collection', 'cat': 'doors-windows', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/doors-cad-blocks-elevation-02.html', 'fmt': 'DWG'}, {'name': 'Doors Double Large Doors Elevation CAD Blocks Collection', 'cat': 'doors-windows', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/doors-cad-blocks-double-large-doors-elevation.html', 'fmt': 'DWG'}, {'name': 'People Plan Elevation CAD Blocks Collection', 'cat': 'people', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/people-cad-blocks-plan-elevation.html', 'fmt': 'DWG'}, {'name': 'People Filled CAD Blocks Collection', 'cat': 'people', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/people-filled-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'People Elevation CAD Blocks Collection', 'cat': 'people', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/people-elevation-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Ilumination Streetlights CAD Blocks Collection', 'cat': 'electrical', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/ilumination-streetlights-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Ilumination Table Lamps CAD Blocks Collection', 'cat': 'electrical', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/ilumination-table-lamps-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Ilumination Wall Lights CAD Blocks Collection', 'cat': 'electrical', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/ilumination-wall-lights-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Ilumination Ceiling Lights CAD Blocks Collection', 'cat': 'electrical', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/ilumination-ceiling-lights-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Ilumination Floor Lamps CAD Blocks Collection', 'cat': 'electrical', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/ilumination-floor-lamps-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Others Standard Steel Sections CAD Blocks Collection', 'cat': 'other', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/others-cad-blocks-standard-steel-sections.html', 'fmt': 'DWG'}, {'name': 'North Symbols CAD Blocks Collection', 'cat': 'other', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/north-symbols-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Closets CAD Blocks Collection', 'cat': 'other', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/closets-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Decorative Figures CAD Blocks Collection', 'cat': 'other', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/decorative-figures-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Clothes Accesories CAD Blocks Collection', 'cat': 'other', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/clothes-accesories-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Playground Equipment CAD Blocks Collection', 'cat': 'other', 'source': 'cad-blocks.net', 'url': 'https://cad-blocks.net/playground-equipment-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Dining Tables Chairs', 'cat': 'furniture', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/dining-tables-chairs/', 'fmt': 'DWG/ZIP'}, {'name': 'Single Family House Project Dwg', 'cat': 'plans', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/single-family-house-project-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Full Indoor Swimming Pool', 'cat': 'doors-windows', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/full-indoor-swimming-pool/', 'fmt': 'DWG/ZIP'}, {'name': 'Whirlpool Bath Installation Dwg', 'cat': 'bathroom', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/whirlpool-bath-installation-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Peugeot Car Top Dwg', 'cat': 'vehicles', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/peugeot-car-top-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Horse Stables Cad', 'cat': 'furniture', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/horse-stables-cad/', 'fmt': 'DWG/ZIP'}, {'name': 'Table Lamps Cad', 'cat': 'electrical', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/table-lamps-cad/', 'fmt': 'DWG/ZIP'}, {'name': 'Table Tennis', 'cat': 'furniture', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/table-tennis/', 'fmt': 'DWG/ZIP'}, {'name': 'People Lie In Bed Dwg', 'cat': 'bedroom', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/people-lie-in-bed-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Cars Dwg', 'cat': 'vehicles', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/cars-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Luxury Villa Project Cad', 'cat': 'plans', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/luxury-villa-project-cad/', 'fmt': 'DWG/ZIP'}, {'name': '3D Table Collection Dwg', 'cat': 'furniture', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/3d-table-collection-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'People On Skateboard Dwg', 'cat': 'people', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/people-on-skateboard-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Truck With Winch For Vehicles Dwg', 'cat': 'vehicles', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/truck-with-winch-for-vehicles-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Spotlight', 'cat': 'electrical', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/spotlight/', 'fmt': 'DWG/ZIP'}, {'name': 'People Running Dwg', 'cat': 'people', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/people-running-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Home Casa Das Canoe Niemeyer Plan', 'cat': 'plans', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/home-casa-das-canoe-niemeyer-plan/', 'fmt': 'DWG/ZIP'}, {'name': 'Carousel Drawing', 'cat': 'vehicles', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/carousel-drawing/', 'fmt': 'DWG/ZIP'}, {'name': 'Sliding Door Dwg', 'cat': 'doors-windows', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/sliding-door-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Deciduous Trees Dwg', 'cat': 'vegetation', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/deciduous-trees-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'People Riding Bikes Dwg', 'cat': 'people', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/people-riding-bikes-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Tables With Computers Dwg', 'cat': 'furniture', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/tables-with-computers-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Wooden Doors Dwg', 'cat': 'doors-windows', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/wooden-doors-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'People In Pool', 'cat': 'people', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/people-in-pool/', 'fmt': 'DWG/ZIP'}, {'name': '3D Indoor Plant Dwg', 'cat': 'doors-windows', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/3d-indoor-plant-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Office Table Computer Dwg', 'cat': 'furniture', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/office-table-computer-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Wheelchair 3D', 'cat': 'furniture', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/wheelchair-3d/', 'fmt': 'DWG/ZIP'}, {'name': 'Staircase Detailing Dwg', 'cat': 'stairs', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/staircase-detailing-dwg/', 'fmt': 'DWG/ZIP'}, {'name': '3D Tree Dwg', 'cat': 'vegetation', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/3d-tree-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'People Skateboarders Dwg', 'cat': 'people', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/people-skateboarders-dwg/', 'fmt': 'DWG/ZIP'}, {'name': '5 Stars Hotel Plan Project Cad', 'cat': 'plans', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/5-stars-hotel-plan-project-cad/', 'fmt': 'DWG/ZIP'}, {'name': 'Blocks Bathroom Furniture Dwg', 'cat': 'bathroom', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/blocks-bathroom-furniture-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Disabled Toilet Arrangement Dwg', 'cat': 'bathroom', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/disabled-toilet-arrangement-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Medical Table Stretcher 3D', 'cat': 'furniture', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/medical-table-stretcher-3d/', 'fmt': 'DWG/ZIP'}, {'name': 'Billiards Table Top View Dwg', 'cat': 'furniture', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/billiards-table-top-view-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Project Kitchen Cad', 'cat': 'kitchen', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/project-kitchen-cad/', 'fmt': 'DWG/ZIP'}, {'name': 'Bbq Plan Grill Dwg', 'cat': 'plans', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/bbq-plan-grill-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Table Lamps Dwg', 'cat': 'electrical', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/table-lamps-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'People In Top View Dwg', 'cat': 'people', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/people-in-top-view-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'People Swimming Dwg', 'cat': 'people', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/people-swimming-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'People Golf Dwg', 'cat': 'people', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/people-golf-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Carpet Dwg', 'cat': 'vehicles', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/carpet-dwg/', 'fmt': 'DWG/ZIP'}, {'name': '3D Bathroom Dwg', 'cat': 'bathroom', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/3d-bathroom-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'House Plan Three Bedroom', 'cat': 'bedroom', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/house-plan-three-bedroom/', 'fmt': 'DWG/ZIP'}, {'name': 'Car With Doors Open Dwg', 'cat': 'doors-windows', 'source': 'dwgfree.com', 'url': 'https://dwgfree.com/product/car-with-doors-open-dwg/', 'fmt': 'DWG/ZIP'}, {'name': 'Introduction To Structural Analysis Key', 'cat': 'structural', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2024/10/introduction-to-structural-analysis-key.html', 'fmt': 'DWG'}, {'name': 'Modern House Plan Dwg', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/12/modern-house-plan-dwg.html', 'fmt': 'DWG'}, {'name': 'Gas Station And Vehicle Service Dwg', 'cat': 'vehicles', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2024/02/gas-station-and-vehicle-service-dwg.html', 'fmt': 'DWG'}, {'name': 'Different Structural Details Dwg', 'cat': 'structural', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/04/different-structural-details-dwg.html', 'fmt': 'DWG'}, {'name': 'Ransportations Vehicles Lorries', 'cat': 'vehicles', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/10/ransportations-vehicles-lorries.html', 'fmt': 'DWG'}, {'name': 'Structural Steel Connections Dwg', 'cat': 'structural', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/04/structural-steel-connections-dwg.html', 'fmt': 'DWG'}, {'name': 'Floors Of Mall Office And Leisure Dwg', 'cat': 'office', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/09/floors-of-mall-office-and-leisure-dwg.html', 'fmt': 'DWG'}, {'name': '2D 3D Floor Plan Details Of Hotel Building Dwg File', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2019/04/2D-3D-FLOOR-PLAN-DETAILS-OF-HOTEL-BUILDING-DWG-FILE.html', 'fmt': 'DWG'}, {'name': '3 Story House Complete Project Dwg', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/05/3-story-house-complete-project-dwg.html', 'fmt': 'DWG'}, {'name': 'Multi Story Car Park Dwg', 'cat': 'vehicles', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2022/01/multi-story-car-park-dwg.html', 'fmt': 'DWG'}, {'name': 'Architectural Details Of Various Bathrooms', 'cat': 'bathroom', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/05/architectural-details-of-various-bathrooms.html', 'fmt': 'DWG'}, {'name': 'Modern Bungalow House Sketchup File', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/06/MODERN-BUNGALOW-HOUSE-SketchUp-File.html', 'fmt': 'DWG'}, {'name': 'Laser Cut Stool Furniture Plans Dxf File', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/08/laser-cut-stool-furniture-plans-dxf-file.html', 'fmt': 'DWG'}, {'name': 'Single Family House Project', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/05/Single-Family-House-Project.html', 'fmt': 'DWG'}, {'name': 'Design Of Spiral Stair Excel Sheet', 'cat': 'stairs', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/05/design-of-spiral-stair-excel-sheet.html', 'fmt': 'DWG'}, {'name': 'Lighting Layout Plan Detail And Electrical Legend General Note', 'cat': 'electrical', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/05/Lighting-layout-plan-detail-And-Electrical-Legend-General-Note.html', 'fmt': 'DWG'}, {'name': 'House Door And Window Cad Blocks', 'cat': 'doors-windows', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/05/house-door-and-window-cad-blocks.html', 'fmt': 'DWG'}, {'name': 'Kids Bunk Bed Dxf File', 'cat': 'bedroom', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/08/kids-bunk-bed-dxf-file.html', 'fmt': 'DWG'}, {'name': 'Opera House', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/04/opera-house.html', 'fmt': 'DWG'}, {'name': 'Technical File For Office Building', 'cat': 'office', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/06/technical-file-for-office-building.html', 'fmt': 'DWG'}, {'name': 'House Dwg Project', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/04/House-Dwg-Project.html', 'fmt': 'DWG'}, {'name': 'Low Income House', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/04/Low-income-house.html', 'fmt': 'DWG'}, {'name': '2 Floors Office Building Dwg', 'cat': 'office', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/06/2-floors-Office-building-DWG.html', 'fmt': 'DWG'}, {'name': 'Luxury House Complete With All Plans Dwg', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/10/luxury-house-complete-with-all-plans-dwg.html', 'fmt': 'DWG'}, {'name': 'Details Of Typical Aluminum Windows Dwg Pdf', 'cat': 'doors-windows', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/02/Details-Of-Typical-Aluminum-Windows-DWG-PDF.html', 'fmt': 'DWG'}, {'name': 'Structural Steel Roof Truss Dwg', 'cat': 'structural', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/08/structural-steel-roof-truss-dwg.html', 'fmt': 'DWG'}, {'name': 'Front 3D Model Drawing Details Of Residential House Rvt File', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2019/03/front-3d-model-drawing-details-of-residential-house-rvt-file.html', 'fmt': 'DWG'}, {'name': '2 Storey House Plans 8 X 15 Dwg', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/04/2-storey-house-plans-8-x-15-dwg.html', 'fmt': 'DWG'}, {'name': 'Museum Plan Dwg', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2020/11/museum-plan-dwg.html', 'fmt': 'DWG'}, {'name': 'High Rise Building Construction Plans', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/03/high-rise-building-construction-plans.html', 'fmt': 'DWG'}, {'name': 'Three Levels House 20X11M Dwg', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/03/three-levels-house-20x11m-dwg.html', 'fmt': 'DWG'}, {'name': 'Warehouse Building Structural Details', 'cat': 'structural', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/03/warehouse-building-structural-details.html', 'fmt': 'DWG'}, {'name': 'Modern House With Two Floors Skp', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/03/modern-house-with-two-floors-skp.html', 'fmt': 'DWG'}, {'name': 'North American Style House Dwg', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/03/north-american-style-house-dwg.html', 'fmt': 'DWG'}, {'name': 'Duplex House Free Download Dwg', 'cat': 'plans', 'source': 'freecadfiles.com', 'url': 'https://www.freecadfiles.com/2021/03/duplex-house-free-download-dwg.html', 'fmt': 'DWG'}]

def build_blocks_library(lang):
    t = UI[lang]; pre = prefix(lang); ar = lang == "ar"
    n = len(BLOCKS_LIB)
    sources = ["blocks.draftsperson.net","cad-blocks.net","dwgfree.com","freecadfiles.com","cadblocksfree.com"]
    if ar:
        h1 = "مكتبة البلوكات — دليل بلوكات أوتوكاد مجانية"
        sub = (f"دليل منظم فيه {n} بلوكاً ومجموعة بلوكات DWG مجانية من مواقع متخصصة، مرتبة بالتصنيف مع وصفنا الخاص لكل بلوك. "
               "الملفات مستضافة لدى مواقع المصدر وتخضع لشروطها؛ زر التنزيل يأخذك إلى صفحة المصدر للتنزيل من هناك. "
               "بلوكاتنا الأصلية تجدها في قسم البلوكات المجانية بالمتجر كحزم ZIP.")
        search_ph, search_lbl, f_all = "ابحث باسم البلوك أو التصنيف أو المصدر...", "بحث مكتبة البلوكات", "الكل"
        title = "مكتبة البلوكات — بلوكات أوتوكاد DWG مجانية مرتبة بالتصنيف"
        desc = f"دليل {n} بلوك أوتوكاد DWG مجاني: أثاث وحمامات ومطابخ وأبواب ومركبات ونباتات وكهرباء وأشخاص، مع وصف عربي وإنجليزي ورابط تنزيل من المصدر."
        ext_lbl, src_lbl, fmt_lbl = "التنزيل من المصدر ↗", "المصدر", "الصيغة"
        notice = ("تنبيه: هذه البلوكات من مواقع طرف ثالث، حقوقها لأصحابها، والتنزيل يتم من موقع المصدر وفق شروطه. "
                  "تحقق دائماً من الوحدات والمقياس بعد الإدراج، وجرّب على نسخة من رسمك.")
        own_h = "بلوكات CAD Lisp الأصلية"
        own_p = "حزم بلوكات أصلية من عملنا، مستضافة هنا كملفات ZIP مع شرح تثبيت بالإنجليزية والعربية."
        own_b = "بلوكاتنا المجانية"
        cbf_note = "موقع cadblocksfree.com سوق بلوكات مجانية ومدفوعة من بائعين متعددين؛ تصفحه مباشرة واقرأ شروط كل ملف عند مصدره."
    else:
        h1 = "Blocks Library — Free AutoCAD Blocks Directory"
        sub = (f"An organised directory of {n} free DWG blocks and block collections from specialist sites, grouped by category "
               "with our own description for each entry. Files are hosted by the source sites under their terms; "
               "the download button takes you to the source page. Our own original block packs are in the store free blocks section as ZIP.")
        search_ph, search_lbl, f_all = "Search by block name, category or source...", "Search the blocks library", "All"
        title = "Blocks Library — Free AutoCAD DWG Blocks by Category"
        desc = f"Directory of {n} free AutoCAD DWG blocks: furniture, bathroom, kitchen, doors, vehicles, vegetation, electrical and people, with English/Arabic descriptions and source download links."
        ext_lbl, src_lbl, fmt_lbl = "Download at source ↗", "Source", "Format"
        notice = ("Note: these blocks belong to third-party sites and their owners; download from the source under its terms. "
                  "Always check units and scale after inserting, and test on a copy of your drawing.")
        own_h = "Original CAD Lisp block packs"
        own_p = "Our own original block packs, hosted here as ZIP with English/Arabic install guide."
        own_b = "Our free blocks"
        cbf_note = "cadblocksfree.com is a marketplace of free and premium blocks from many sellers; browse it directly and read each file's terms at its source."
    def card(e):
        cat = BLOCK_CATS[e["cat"]][1 if ar else 0]
        if ar:
            d = f"بلوك {cat} بصيغة {e['fmt']} لرسومات أوتوكاد: {e['name']}. التنزيل من موقع المصدر {e['source']} وفق شروطه."
        else:
            d = f"{cat} block in {e['fmt']} format for AutoCAD drawings: {e['name']}. Download from {e['source']} under its terms."
        return f"""<div class="card" data-card="{e['cat']}">
<div class="row"><span class="badge cat">{esc(cat)}</span><span class="badge free">{esc(e['fmt'])}</span></div>
<h3>{esc(e['name'])}</h3><p>{esc(d)}</p>
<p class="meta">{src_lbl}: {esc(e['source'])}</p>
<div class="row"><span class="price free">{t['free']}</span><a class="btn blue small" href="{esc(e['url'])}" rel="noopener" target="_blank">{ext_lbl}</a></div>
</div>"""
    buttons = f'<button class="on" data-f="all">{f_all}</button>' + "".join(
        f'<button data-f="{c}">{esc(BLOCK_CATS[c][1 if ar else 0])}</button>'
        for c in BLOCK_CATS if any(x["cat"] == c for x in BLOCKS_LIB))
    groups = ""
    for c in BLOCK_CATS:
        items = [x for x in BLOCKS_LIB if x["cat"] == c]
        if not items: continue
        groups += f"""<div data-group="{c}"><h2 class="sec" style="margin-top:34px">{esc(BLOCK_CATS[c][1 if ar else 0])} ({len(items)})</h2>
<div class="grid" style="margin-top:16px">{''.join(card(x) for x in items)}</div></div>"""
    src_sections = ""
    for s in sources:
        items = [x for x in BLOCKS_LIB if x["source"] == s]
        if s == "cadblocksfree.com":
            src_sections += f"""<div class="card"><h3>cadblocksfree.com</h3><p>{cbf_note}</p>
<div class="row"><span class="price free">{t['free']}</span><a class="btn blue small" href="https://www.cadblocksfree.com/" rel="noopener" target="_blank">{ext_lbl}</a></div></div>"""
        else:
            src_sections += f"""<div class="card"><h3>{esc(s)}</h3><p>{len(items)} {'بلوكاً في هذا الدليل' if ar else 'entries in this directory'} · DWG</p>
<div class="row"><span class="price free">{t['free']}</span><a class="btn blue small" href="https://{esc(s)}/" rel="noopener" target="_blank">{ext_lbl}</a></div></div>"""
    body = f"""{crumbs([(t['home'], pre + '/'), ({'مكتبة البلوكات' if ar else 'Blocks Library'}, None)])}
<section class="block"><div class="wrap"><h1 class="sec">{h1}</h1>
<p class="sub">{sub}</p>
<p class="sub"><b>{notice}</b></p>
<input class="search" id="search" type="search" placeholder="{search_ph}" aria-label="{search_lbl}">
<div class="filters">{buttons}</div>
{groups}
<h2 class="sec" style="margin-top:40px">{'مواقع المصدر' if ar else 'Source sites'}</h2>
<div class="grid" style="margin-top:16px">{src_sections}</div>
<h2 class="sec" style="margin-top:40px">{own_h}</h2>
<p class="sub">{own_p}</p>
<p><a class="btn blue" href="{pre}/blocks/free/">{own_b}</a></p>
</div></section>
<div class="wrap">{adslot(lang)}</div>"""
    emit(pre + "/blocks-library/", title, desc, body, lang=lang,
         jsonld={"@context": "https://schema.org", "@type": "ItemList", "name": title,
                 "description": desc, "url": BASE + pre + "/blocks-library/", "inLanguage": lang,
                 "numberOfItems": n,
                 "itemListElement": [{"@type": "ListItem", "position": i+1, "name": e["name"], "url": e["url"]}
                                     for i, e in enumerate(BLOCKS_LIB[:50])]})


def build_lang(lang):
    t = UI[lang]; pre = prefix(lang); ar = lang == "ar"
    free = [p for p in PRODUCTS if p["tier"] == "free"]
    premium = [p for p in PRODUCTS if p["tier"] == "premium"]

    # ---- home ----
    cats_html = "".join(f"""<div class="catcard">{icon({'lisp':'layers','blocks':'blocks','plans':'plan'}[c])}
<h3>{CATS[c][1] if ar else CATS[c][0]}</h3><p>{CATDESC_AR[c] if ar else CATS[c][2]}</p>
<a class="pill" href="{pre}/{c}/free/">{t['free']}</a><a class="pill" href="{pre}/{c}/premium/">{t['premium']}</a></div>""" for c in CATS)
    if ar:
        hero_h1 = "ليسبات وبلوكات ومخططات توفر ساعات هندسية"
        hero_p = "CAD Lisp متجر متخصص لمن يرسم ببرنامج أوتوكاد: ليسبات أصلية مجانية تنزّلها اليوم، ومكتبات بلوكات نظيفة بالمتر، ومخططات قابلة للتعديل، وأدوات مدفوعة مبنية من عمل مشاريع حقيقي."
        hero_b1, hero_b2 = "تصفح المتجر", "احصل على ليسبات مجانية"
        s1, s1sub = "تسوق حسب الفئة", "لكل فئة قسم مجاني بملفات حقيقية قابلة للتنزيل وقسم مدفوع للأدوات والمجموعات الاحترافية."
        s2, s2sub = "تنزيلات مجانية جاهزة اليوم", "دون حساب ودون حيل فتح: زر تنزيل واحد واضح التسمية في كل صفحة منتج، والملف حزمة ZIP مع شرح تثبيت بالإنجليزية والعربية."
        s3, s3sub = "أدوات ومجموعات مدفوعة", "إضافات احترافية ومكتبات أكبر وخدمات تصميم. انضم لقائمة الانتظار أو أرسل طلباً؛ نؤكد السعر والتسليم قبل أي دفع."
        s4, s4sub = "تعلّم أثناء التنزيل", "شروحات أصلية في ستايلات الأبعاد ومقاييس الطباعة ومعايير الطبقات وتسليم DWG نظيف."
        read = "اقرأ الشرح"
        home_title = "متجر ليسبات وبلوكات ومخططات أوتوكاد"
        home_desc = "نزّل ليسبات AutoLISP أصلية مجانية ومكتبات بلوكات أوتوكاد بالمتر ومخططات قابلة للتعديل. إضافات ليسب مدفوعة وحزم بلوكات ومخططات فلل للمهندسين والرسامين."
    else:
        hero_h1 = "AutoLISP routines, blocks and floor plans that save engineering hours"
        hero_p = "CAD Lisp is a specialist store for people who draft with AutoCAD software: original free LISP routines you can download today, clean metric block libraries, editable floor plans, and premium tools built from real project work."
        hero_b1, hero_b2 = "Browse the store", "Get free LISP routines"
        s1, s1sub = "Shop by category", "Every category has a free section with real downloadable files and a premium section for professional tools and collections."
        s2, s2sub = "Free downloads, ready today", "No account, no unlock tricks: one clearly labelled download button on each product page, delivered as a ZIP with an English/Arabic install guide."
        s3, s3sub = "Premium tools and collections", "Professional add-ons, larger libraries and design services. Join the waiting list or place an order request; we confirm price and delivery before any payment."
        s4, s4sub = "Learn while you download", "Original tutorials on dimension styles, plot scales, layer standards and clean DWG delivery."
        read = "Read tutorial"
        home_title = "AutoLISP Routines, Blocks and Floor Plans Store"
        home_desc = "Download original free AutoLISP routines, metric AutoCAD block libraries and editable floor plans. Premium LISP add-ons, block packs and villa plans for engineers and drafters."
    art_cards = "".join(
        f'<div class="card"><div class="cover"><a href="{pre}/blog/{a["slug"]}/"><img src="/assets/covers/{a["slug"]}.webp" alt="{esc(AR_ARTICLES[a["slug"]][0] if ar else a["title"])}" loading="lazy" width="640" height="640"></a></div><h3><a href="{pre}/blog/{a["slug"]}/">{esc(AR_ARTICLES[a["slug"]][0] if ar else a["title"])}</a></h3>'
        f'<p>{esc(AR_ARTICLES[a["slug"]][1] if ar else a["desc"])}</p>'
        f'<a href="{pre}/blog/{a["slug"]}/">{read}</a></div>' for a in ARTICLES[:3])
    body = f"""
<div class="hero"><div class="wrap">
<div class="cmdline">Command: <b>KDIM</b> &nbsp;·&nbsp; TLEN &nbsp;·&nbsp; BCNT &nbsp;·&nbsp; ALAB</div>
<h1>{hero_h1}</h1>
<p>{hero_p}</p>
<a class="btn" href="{pre}/shop/">{hero_b1}</a><a class="btn ghost" href="{pre}/lisp/free/">{hero_b2}</a>
</div></div>
<section class="block"><div class="wrap"><h2 class="sec">{s1}</h2>
<p class="sub">{s1sub}</p>
<div class="cats">{cats_html}</div></div></section>
<div class="wrap">{adslot(lang)}</div>
<section class="block"><div class="wrap"><h2 class="sec">{s2}</h2>
<p class="sub">{s2sub}</p>
<div class="grid">{''.join(card(p, lang) for p in free)}</div></div></section>
<section class="block"><div class="wrap"><h2 class="sec">{'مكتبة المجتمع — ليسبات مفتوحة المصدر' if ar else 'Community Library — Open-Source LISP Tools'}</h2>
<p class="sub">{(str(len(LIBRARY)) + ' أداة AutoLISP مفتوحة المصدر من مؤلفين آخرين، كل أداة منسوبة لمؤلفها مع ترخيصها ومصدرها، تنزيل ZIP مجاني.') if ar else (str(len(LIBRARY)) + ' open-source AutoLISP tools by other authors, each credited with its license and source, free ZIP download.')}</p>
<p><a class="btn blue" href="{pre}/library/">{'تصفح مكتبة المجتمع' if ar else 'Browse the Community Library'} ({len(LIBRARY)})</a></p>
</div></section>

<section class="block"><div class="wrap"><h2 class="sec">{'مكتبة البلوكات — دليل بلوكات DWG مجانية' if ar else 'Blocks Library — Free DWG Blocks Directory'}</h2>
<p class="sub">{(str(len(BLOCKS_LIB)) + ' بلوكاً ومجموعة DWG مجانية مرتبة بالتصنيف مع وصف عربي وإنجليزي، والتنزيل من مواقع المصدر وفق شروطها.') if ar else (str(len(BLOCKS_LIB)) + ' free DWG blocks and collections organised by category with English/Arabic descriptions, downloaded from the source sites under their terms.')}</p>
<p><a class="btn blue" href="{pre}/blocks-library/">{'تصفح مكتبة البلوكات' if ar else 'Browse the Blocks Library'} ({len(BLOCKS_LIB)})</a></p>
</div></section>
<section class="block"><div class="wrap"><h2 class="sec">{s3}</h2>
<p class="sub">{s3sub}</p>
<div class="grid">{''.join(card(p, lang) for p in premium)}</div></div></section>
<div class="wrap">{adslot(lang)}</div>
<section class="block"><div class="wrap"><h2 class="sec">{s4}</h2>
<p class="sub">{s4sub}</p>
<div class="grid">{art_cards}</div>
</div></section>"""
    emit(pre + "/", home_title, home_desc, body, lang=lang,
         jsonld={"@context": "https://schema.org", "@type": "WebSite", "name": "CAD Lisp",
                 "url": BASE + pre + "/", "inLanguage": lang})

    # ---- shop ----
    if ar:
        shop_h1, shop_sub = "كل المنتجات", "فلتر حسب الفئة أو مجاني/مدفوع، أو ابحث بالاسم أو الأمر أو كلمة مفتاحية."
        search_ph, search_lbl = "ابحث عن منتجات وأوامر وبلوكات ومخططات...", "بحث المنتجات"
        f_all = "الكل"
        shop_title, shop_desc = "تسوق كل موارد أوتوكاد", "تصفح كل منتجات CAD Lisp: ليسبات مجانية ومدفوعة ومكتبات بلوكات ومخططات."
    else:
        shop_h1, shop_sub = "All products", "Filter by category or free/premium, or search by name, command or keyword."
        search_ph, search_lbl = "Search products, commands, blocks, plans...", "Search products"
        f_all = "All"
        shop_title, shop_desc = "Shop All AutoCAD Resources", "Browse every CAD Lisp product: free and premium AutoLISP routines, block libraries and floor plans."
    body = f"""{crumbs([(t['home'], pre + '/'), (t['shop'], None)])}
<section class="block"><div class="wrap"><h1 class="sec">{shop_h1}</h1>
<p class="sub">{shop_sub}</p>
<input class="search" id="search" type="search" placeholder="{search_ph}" aria-label="{search_lbl}">
<div class="filters">
<button class="on" data-f="all">{f_all}</button><button data-f="free">{t['free']}</button><button data-f="premium">{t['premium']}</button>
<button data-f="lisp">LISP</button><button data-f="blocks">{'بلوكات' if ar else 'Blocks'}</button><button data-f="plans">{'مخططات' if ar else 'Plans'}</button></div>
<div class="grid">{''.join(card(p, lang) for p in PRODUCTS)}</div></div></section>
<div class="wrap">{adslot(lang)}</div>"""
    emit(pre + "/shop/", shop_title, shop_desc, body, lang=lang)

    # ---- category + tier pages ----
    for c in CATS:
        title = CATS[c][1] if ar else CATS[c][0]
        desc = CATDESC_AR[c] if ar else CATS[c][2]
        items = [p for p in PRODUCTS if p["cat"] == c]
        body = f"""{crumbs([(t['home'], pre + '/'), (title, None)])}
<section class="block"><div class="wrap"><h1 class="sec">{title}</h1>
<p class="sub">{desc}</p>
<p><a class="pill" href="{pre}/{c}/free/">{'القسم المجاني' if ar else 'Free section'}</a><a class="pill" href="{pre}/{c}/premium/">{'القسم المدفوع' if ar else 'Premium section'}</a></p>
<div class="grid">{''.join(card(p, lang) for p in items)}</div></div></section>
<div class="wrap">{adslot(lang)}</div>"""
        emit(f"{pre}/{c}/", title, desc, body, lang=lang)
        for tier in ("free", "premium"):
            titems = [p for p in items if p["tier"] == tier]
            tlabel = t[tier]
            if ar:
                tier_sub = ("ملفات حقيقية مجانية التنزيل والاستخدام في عملك بموجب ترخيص CAD Lisp، تُسلَّم حزم ZIP مع شرح تثبيت."
                            if tier == "free" else
                            "أدوات ومجموعات احترافية. طلبات الشراء تُؤكَّد بالبريد بالسعر وتفاصيل التسليم قبل أي دفع.")
                tier_title = f"{title} — {tlabel}"
                tier_desc = f"{title} ({tlabel}) في CAD Lisp. {desc}"
            else:
                tier_sub = ("Real files, free to download and use in your work under the CAD Lisp license, delivered as ZIP packages with an install guide."
                            if tier == "free" else
                            "Professional tools and collections. Order requests are confirmed by email with price and delivery details before any payment.")
                tier_title = f"{tlabel} {title}"
                tier_desc = f"{tlabel} {title.lower()} at CAD Lisp. {desc}"
            body = f"""{crumbs([(t['home'], pre + '/'), (title, f'{pre}/{c}/'), (tlabel, None)])}
<section class="block"><div class="wrap"><h1 class="sec">{tier_title}</h1>
<p class="sub">{tier_sub}</p>
<div class="grid">{''.join(card(p, lang) for p in titems)}</div></div></section>
<div class="wrap">{adslot(lang)}</div>"""
            emit(f"{pre}/{c}/{tier}/", tier_title, tier_desc, body, lang=lang)

    # ---- product pages ----
    for p in PRODUCTS:
        related = [q for q in PRODUCTS if q["cat"] == p["cat"] and q["slug"] != p["slug"]][:3]
        name, short = pname(p, lang), pshort(p, lang)
        feats_list = AR_PRODUCTS[p["slug"]][1] if ar else p["features"]
        usage = AR_PRODUCTS[p["slug"]][2] if ar else p["usage"]
        if p["tier"] == "free":
            action = (f'<a class="btn green" href="/{p["zip"]}" download>'
                      f'{"تنزيل الحزمة المجانية ZIP" if ar else "Download free ZIP package"}</a>')
            note = ("تنزيل مجاني. دون حساب. الحزمة ZIP تحتوي الملف وشرح تثبيت بالإنجليزية والعربية. اختبر على نسخة من مخططك أولاً."
                    if ar else
                    "Free download. No account needed. The ZIP contains the file plus an English/Arabic install guide. Please test on a copy of your drawing first.")
        elif p.get("status") == "order":
            action = f"""<button class="btn" onclick="addToCart('{p['slug']}','{esc(name)}',{p['price']})">{'أضف إلى السلة' if ar else 'Add to cart'}</button>
<p><a href="{pre}/checkout/">{'إلى صفحة الطلب' if ar else 'Go to checkout / order form'}</a></p>"""
            note = ("طلب شراء: نؤكد النطاق والسعر ومدة التسليم بالبريد قبل أي دفع."
                    if ar else
                    "Order request: we confirm scope, price and delivery time by email before any payment is made.")
        else:
            action = f"""<button class="btn" onclick="addToCart('{p['slug']}','{esc(name)}',{p['price']})">{'انضم لقائمة الانتظار' if ar else 'Join waiting list'}</button>
<p><a href="{pre}/checkout/">{'أرسل طلب قائمة الانتظار' if ar else 'Send waiting-list request'}</a></p>"""
            note = ("قيد الإعداد. انضم لقائمة الانتظار وسنراسلك عند الإطلاق؛ لا يُؤخذ دفع الآن."
                    if ar else
                    "In preparation. Join the waiting list and we will email you at launch; no payment is taken now.")
        feats = "".join(f"<li>{esc(f)}</li>" for f in feats_list)
        if ar:
            h_what, h_how, h_lic = "ماذا يفعل", "طريقة الاستخدام", "الترخيص والسلامة"
            lic_text = (f'عمل أصلي من CAD Lisp يُقدَّم بموجب <a href="{pre}/license/">ترخيص CAD Lisp</a>: '
                        "استخدمه في مخططاتك ومخططات عملائك؛ لا تعيد بيع الملفات نفسها أو توزيعها أو إعادة رفعها. "
                        "الروتينات لا تحفظ مخططك تلقائياً أبداً، والإجراءات المدمرة تطلب تأكيداً. اختبر دائماً على نسخة من مخطط قبل استخدام الإنتاج واحتفظ بنسخك الاحتياطية.")
            spec_rows = [("الأمر / الصيغة", f'<span class="cmd">{esc(p.get("command",""))}</span>'),
                         ("الإصدار", esc(p.get("version", ""))),
                         ("صيغة التنزيل", "ZIP (الملف + README بالإنجليزية والعربية)" if p["tier"] == "free" else "تسليم بالبريد"),
                         ("الوحدات", "متر (حيث ينطبق)"),
                         ("التوافق", "برنامج أوتوكاد بدعم AutoLISP (ويندوز)؛ ملفات DXF تفتح في معظم برامج الكاد"),
                         ("التسليم", "تنزيل فوري" if p["tier"] == "free" else "تسليم بالبريد بعد تأكيد الطلب")]
            related_h = "منتجات ذات صلة"
            other = f'<p class="ar" dir="ltr" lang="en">{esc(p["short"])}</p>'
        else:
            h_what, h_how, h_lic = "What it does", "How to use it", "License and safety"
            lic_text = (f'Original CAD Lisp work, supplied under the <a href="{pre}/license/">CAD Lisp license</a>: '
                        "use it in your own and client drawings; do not resell, redistribute or re-upload the files themselves. "
                        "Routines never save your drawing automatically, and destructive actions ask for confirmation. "
                        "Always test on a copy of a drawing before production use, and keep your own backups.")
            spec_rows = [("Command / format", f'<span class="cmd">{esc(p.get("command",""))}</span>'),
                         ("Version", esc(p.get("version", ""))),
                         ("Download format", "ZIP (file + EN/AR README)" if p["tier"] == "free" else "Email delivery"),
                         ("Units", "Metres (where applicable)"),
                         ("Compatibility", "AutoCAD software with AutoLISP support (Windows); DXF files open in most CAD software"),
                         ("Delivery", "Instant download" if p["tier"] == "free" else "Email delivery after confirmed order")]
            related_h = "Related products"
            other = f'<p class="ar" dir="rtl" lang="ar">{esc(p["ar"])}</p>'
        spec = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in spec_rows)
        cat_title = CATS[p["cat"]][1] if ar else CATS[p["cat"]][0]
        body = f"""{crumbs([(t['home'], pre + '/'), (cat_title, f"{pre}/{p['cat']}/"), (name, None)])}
<div class="wrap"><div class="prod">
<div class="main"><div class="cover"><img src="/assets/covers/{p['slug']}.webp" alt="{esc(name)}" width="640" height="640"></div>
<h1>{esc(name)}</h1>
<p>{esc(short)}</p>
{other}
<h2>{h_what}</h2><ul class="feat">{feats}</ul>
<h2>{h_how}</h2><p>{esc(usage)}</p>
<h2>{h_lic}</h2>
<p>{lic_text}</p>
</div>
<aside class="side">
<div class="row"><span class="badge {p['tier']}">{t[p['tier']]}</span><span class="badge cat">{cat_title}</span></div>
<p>{price_html(p, lang)}</p>
{action}
<p class="ar">{note}</p>
<table class="spec">{spec}</table>
</aside></div>
{adslot(lang)}
<section class="block"><h2 class="sec">{related_h}</h2>
<div class="grid">{''.join(card(q, lang) for q in related)}</div></section>
</div>"""
        emit(f"{pre}/product/{p['slug']}/", name, short, body, lang=lang,
             jsonld={"@context": "https://schema.org", "@type": "Product", "name": name,
                     "description": short, "brand": {"@type": "Brand", "name": "CAD Lisp"},
                     "url": BASE + f"{pre}/product/{p['slug']}/", "inLanguage": lang, "image": f"{BASE}/assets/covers/{p['slug']}.webp",
                     "offers": {"@type": "Offer", "price": str(p["price"]), "priceCurrency": "USD",
                                "availability": "https://schema.org/InStock" if p["tier"] == "free" else "https://schema.org/PreOrder"}},
             og_image=f"{BASE}/assets/covers/{p['slug']}.webp")

    # ---- blog ----
    if ar:
        blog_h1, blog_sub = "شروحات أوتوكاد", "أدلة عملية أصلية مكتوبة من عمل رسم وهندسة حقيقي: ستايلات الأبعاد ومقاييس الطباعة والبلوكات والطبقات والتسليم النظيف."
        blog_title, blog_desc = "شروحات وأدلة أوتوكاد", "شروحات أصلية في AutoLISP وستايلات الأبعاد وارتفاع نص مقياس الطباعة ومكتبات البلوكات ومعايير الطبقات وفحص DWG قبل التسليم."
    else:
        blog_h1, blog_sub = "AutoCAD Tutorials", "Original, practical guides written from real drafting and engineering work: dimension styles, plot scales, blocks, layers and clean delivery."
        blog_title, blog_desc = "AutoCAD Tutorials and Guides", "Original tutorials on AutoLISP, dimension styles, plot scale text height, block libraries, layer standards and pre-delivery DWG checks."
    blog_cards = "".join(
        f'<div class="card"><div class="cover"><a href="{pre}/blog/{a["slug"]}/"><img src="/assets/covers/{a["slug"]}.webp" alt="" loading="lazy" width="640" height="640"></a></div><h3><a href="{pre}/blog/{a["slug"]}/">{esc(AR_ARTICLES[a["slug"]][0] if ar else a["title"])}</a></h3>'
        f'<p>{esc(AR_ARTICLES[a["slug"]][1] if ar else a["desc"])}</p>'
        f'<a href="{pre}/blog/{a["slug"]}/">{read}</a></div>' for a in ARTICLES)
    body = f"""{crumbs([(t['home'], pre + '/'), (t['tutorials'], None)])}
<section class="block"><div class="wrap"><h1 class="sec">{blog_h1}</h1>
<p class="sub">{blog_sub}</p>
<div class="grid">{blog_cards}</div>
</div></section><div class="wrap">{adslot(lang)}</div>"""
    emit(pre + "/blog/", blog_title, blog_desc, body, lang=lang)
    for a in ARTICLES:
        if ar:
            a_title, a_desc, a_body = AR_ARTICLES[a["slug"]]
            summary = a["ar"]
            foot = f'<p><a href="{pre}/lisp/free/">نزّل ليسبات مجانية</a> · <a href="{pre}/shop/">تصفح المتجر</a></p>'
        else:
            a_title, a_desc, a_body = a["title"], a["desc"], a["body"]
            summary = None
            foot = f'<p><a href="{pre}/lisp/free/">Download free LISP routines</a> · <a href="{pre}/shop/">Browse the store</a></p>'
        parts = [f"<h2>{esc(h)}</h2><p>{esc(x)}</p>" for h, x in a_body]
        mid = len(parts) // 2
        content = "".join(parts[:mid]) + adslot(lang) + "".join(parts[mid:])
        sum_html = f'<p class="ar">{esc(summary)}</p>' if summary else \
            f'<p class="ar" dir="rtl" lang="ar">{esc(a["ar"])}</p>'
        body = f"""{crumbs([(t['home'], pre + '/'), (t['tutorials'], pre + '/blog/'), (a_title, None)])}
<div class="wrap"><article class="post"><h1>{esc(a_title)}</h1><div class="cover"><img src="/assets/covers/{a['slug']}.webp" alt="{esc(a_title)}" width="640" height="640"></div>
{sum_html}{content}
{foot}
</article></div>"""
        emit(f"{pre}/blog/{a['slug']}/", a_title, a_desc, body, lang=lang,
             jsonld={"@context": "https://schema.org", "@type": "Article", "headline": a_title,
                     "description": a_desc, "author": {"@type": "Organization", "name": "CAD Lisp"},
                     "datePublished": TODAY, "inLanguage": lang,
                     "mainEntityOfPage": BASE + f"{pre}/blog/{a['slug']}/", "image": f"{BASE}/assets/covers/{a['slug']}.webp"},
             og_image=f"{BASE}/assets/covers/{a['slug']}.webp")

    # ---- static pages ----
    if ar:
        for path, title, desc, content in AR_PAGES:
            emit(pre + path, title, desc,
                 f'<div class="wrap"><div class="page">{content.format(pre=pre)}</div></div>{adslot(lang)}',
                 lang=lang)
    else:
        for path, title, desc, content in EN_PAGES:
            emit(path, title, desc,
                 f'<div class="wrap"><div class="page">{content.format(pre=pre)}</div></div>{adslot(lang)}',
                 lang=lang)

    # ---- cart + checkout ----
    if ar:
        cart_h1, cart_empty = "سلة التسوق", "سلتك فارغة. المنتجات المجانية تُنزَّل مباشرة من صفحاتها."
        cart_total_lbl, remove_lbl = "المجموع (يُؤكَّد بالبريد): $", "إزالة"
        to_checkout, keep_shopping = "المتابعة إلى صفحة الطلب", "متابعة التسوق"
        cart_note = "الطلبات المدفوعة تُؤكَّد بالبريد بالسعر النهائي وتفاصيل التسليم قبل أي دفع. عناصر قائمة الانتظار لا تُحسب الآن."
        cart_title, cart_desc = "السلة", "سلة CAD Lisp للروتينات المدفوعة وحزم البلوكات والمخططات وخدمات التصميم."
        co_h1 = "إتمام الطلب / طلب الشراء"
        co_intro = "أرسل طلبك أو طلب قائمة الانتظار أدناه. نؤكد التوفر والسعر النهائي وطريقة الدفع ومدة التسليم بالبريد <strong>قبل</strong> أي دفع. المنتجات الرقمية تُسلَّم بالبريد بعد تأكيد الدفع."
        co_name, co_email, co_country = "اسمك", "البريد الإلكتروني", "البلد"
        co_items = "العناصر التي تريدها (سلتك تُرفق تلقائياً)"
        co_notes = "ملاحظات (تفاصيل الأرض للمخططات المخصصة، أسئلة، قائمة انتظار)"
        co_btn = "إرسال طلب الشراء"
        co_title, co_desc = "إتمام الطلب وطلب الشراء", "اطلب منتجات CAD Lisp المدفوعة أو انضم لقائمة انتظار. تأكيد بالبريد قبل أي دفع."
    else:
        cart_h1, cart_empty = "Your cart", "Your cart is empty. Free products download directly from their pages."
        cart_total_lbl, remove_lbl = "Total (to confirm by email): $", "Remove"
        to_checkout, keep_shopping = "Continue to checkout / order form", "Continue shopping"
        cart_note = "Premium orders are confirmed by email with final price and delivery details before any payment. Waiting-list items are not charged now."
        cart_title, cart_desc = "Cart", "Your CAD Lisp cart for premium routines, block packs, plans and design services."
        co_h1 = "Checkout / order request"
        co_intro = "Send your order or waiting-list request below. We confirm availability, final price, payment method and delivery time by email <strong>before</strong> any payment. Digital products are delivered by email after payment confirmation."
        co_name, co_email, co_country = "Your name", "Email", "Country"
        co_items = "Items you want (your cart is attached automatically)"
        co_notes = "Notes (plot details for custom plans, questions, waiting list)"
        co_btn = "Send order request"
        co_title, co_desc = "Checkout and Order Request", "Order premium CAD Lisp products or join a waiting list. Confirmation by email before any payment."
    body = f"""{crumbs([(t['home'], pre + '/'), (t['cart'], None)])}
<div class="wrap"><div class="page"><h1>{cart_h1}</h1>
<div id="cartitems"></div>
<p id="carttotal" style="font-weight:800;font-size:1.2rem"></p>
<p><a class="btn" href="{pre}/checkout/">{to_checkout}</a>
<a class="btn blue" href="{pre}/shop/">{keep_shopping}</a></p>
<p class="ar">{cart_note}</p>
</div></div>
<script>
function renderCart(){{var c=cart();var box=document.getElementById('cartitems');
if(!c.length){{box.innerHTML='<p>{cart_empty}</p>';document.getElementById('carttotal').textContent='';return}}
box.innerHTML=c.map(function(i,idx){{return '<div class="row" style="border-bottom:1px solid #dde3da;padding:12px 0"><span><a href="{pre}/product/'+i.slug+'/">'+i.name+'</a></span><span>$'+i.price+' <button onclick="removeItem('+idx+')" style="margin-inline-start:10px">{remove_lbl}</button></span></div>'}}).join('');
var tot=c.reduce(function(s,i){{return s+i.price}},0);
document.getElementById('carttotal').textContent='{cart_total_lbl}'+tot;}}
function removeItem(idx){{var c=cart();c.splice(idx,1);saveCart(c);renderCart()}}
document.addEventListener('DOMContentLoaded',renderCart);
</script>"""
    emit(pre + "/cart/", cart_title, cart_desc, body, lang=lang)

    body = f"""{crumbs([(t['home'], pre + '/'), (co_h1, None)])}
<div class="wrap"><div class="page"><h1>{co_h1}</h1>
<p>{co_intro}</p>
<form class="order" name="order" method="POST" data-netlify="true" action="{pre}/thanks/">
<input type="hidden" name="form-name" value="order">
<label>{co_name}<input name="name" required></label>
<label>{co_email}<input type="email" name="email" required></label>
<label>{co_country}<input name="country"></label>
<label>{co_items}<textarea name="items" id="orderitems" rows="4" required></textarea></label>
<label>{co_notes}<textarea name="notes" rows="5"></textarea></label>
<button class="btn" type="submit">{co_btn}</button></form>
</div></div>
<script>
document.addEventListener('DOMContentLoaded',function(){{var c=cart();
if(c.length)document.getElementById('orderitems').value=c.map(function(i){{return i.name+' - $'+i.price}}).join('\\n');}});
</script>"""
    emit(pre + "/checkout/", co_title, co_desc, body, lang=lang)
    build_library(lang)
    build_blocks_library(lang)


def build():
    make_zips()
    # Old domain's Search Console verification file must not ship on the new domain.
    old_verify = os.path.join(ROOT, "googlefe9bc722bcac536c.html")
    if os.path.exists(old_verify):
        os.remove(old_verify)
    build_lang("en")
    build_lang("ar")
    # ---- 404 (EN root + AR copy), ads.txt, robots, sitemap, assets ----
    write("/404.html", page("/404.html", "Page Not Found",
          "The page you requested was not found on CAD Lisp.",
          '<div class="wrap"><div class="page"><h1>Page not found</h1>'
          '<p>The page may have moved. Browse the <a href="/shop/">store</a> or the <a href="/blog/">tutorials</a>.</p>'
          '<p dir="rtl" lang="ar">الصفحة غير موجودة. تصفح <a href="/ar/shop/">المتجر</a> أو <a href="/ar/blog/">الشروحات</a>.</p>'
          '</div></div>', lang="en"))
    write("/ar/404.html", page("/ar/404.html", "الصفحة غير موجودة",
          "الصفحة المطلوبة غير موجودة في CAD Lisp.",
          '<div class="wrap"><div class="page"><h1>الصفحة غير موجودة</h1>'
          '<p>ربما نُقلت الصفحة. تصفح <a href="/ar/shop/">المتجر</a> أو <a href="/ar/blog/">الشروحات</a>.</p>'
          '</div></div>', lang="ar"))
    write("/ads.txt", f"google.com, {ADSENSE.replace('ca-','')}, DIRECT, f08c47fec0942fa0\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    def sitemap_entry(u):
        if u.startswith("/ar/") or u == "/ar/":
            en_u, ar_u = counterpart(u, "ar"), u
        else:
            en_u, ar_u = u, counterpart(u, "en")
        return (f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod>"
                f'<xhtml:link rel="alternate" hreflang="en" href="{BASE}{en_u}"/>'
                f'<xhtml:link rel="alternate" hreflang="ar" href="{BASE}{ar_u}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{en_u}"/></url>')
    urls = "".join(sitemap_entry(u) for u in URLS)
    write("/sitemap.xml",
          '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + "</urlset>\n")
    write("/assets/favicon.svg",
          '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
          '<rect width="64" height="64" rx="14" fill="#011936"/>'
          '<path d="M32 12l18 10-18 10-18-10 18-10z" fill="none" stroke="#F9DC5C" stroke-width="4"/>'
          '<path d="M14 34l18 10 18-10" fill="none" stroke="#ED254E" stroke-width="4"/></svg>')
    write("/assets/og-cover.svg",
          '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630">'
          '<rect width="1200" height="630" fill="#011936"/>'
          '<rect x="80" y="150" width="120" height="14" fill="#F9DC5C"/>'
          '<text x="80" y="300" font-family="Arial" font-size="110" font-weight="bold" fill="#ffffff">CAD Lisp</text>'
          '<text x="84" y="380" font-family="Arial" font-size="44" fill="#C2EABD">AutoLISP Routines · Blocks · Floor Plans</text>'
          '<text x="84" y="460" font-family="monospace" font-size="36" fill="#F9DC5C">Command: KDIM</text></svg>')
    write("/netlify.toml", """[build]
  publish = "."
  command = "curl -fsSL -o /tmp/downloads.zip https://github.com/engkhaledalzagri/lispnest/releases/download/downloads-v1/cadlisps-downloads.zip && unzip -o /tmp/downloads.zip -d downloads && python3 -c 'import base64,glob; [open(f[:-4],\\"wb\\").write(base64.b64decode(open(f).read())) for f in glob.glob(\\"assets/covers/*.webp.b64\\")]'"

[[headers]]
  for = "/ads.txt"
  [headers.values]
    Content-Type = "text/plain; charset=UTF-8"
    X-Content-Type-Options = "nosniff"
""")
    write("/README.md", f"""# CAD Lisp

Bilingual (English/Arabic) AutoCAD resources store: original AutoLISP routines,
block libraries and editable floor plans, free and premium.
متجر موارد أوتوكاد ثنائي اللغة (إنجليزي/عربي).

- Live site: {BASE} (Arabic mirror under {BASE}/ar/)
- Regenerate pages: `python3 build.py` (edit PRODUCTS / ARTICLES / AR_* in build.py, then re-run)
- Free downloads are ZIP packages in `downloads/` (file + EN/AR README.txt),
  generated by build.py from the source .lsp/.dxf files beside them.
  NOTE: ZIPs are binary and cannot go through the GitHub snapshot push;
  they must reach the host by another route (e.g. direct Netlify deploy or
  GitHub release assets) or downloads will 404.
- Community Library (/library/, /ar/library/): 82 third-party open-source LISP tools
  redistributed unchanged under their authors' licenses with attribution (not CAD Lisp originals).
- Blocks Library (/blocks-library/, /ar/blocks-library/): directory of third-party free DWG blocks; files hosted by source sites under their terms, download links point to source pages (no third-party DWGs hosted here).
- Premium files are never committed to this repository.
- AdSense publisher: {ADSENSE} (ads.txt at site root)

AutoCAD is a trademark of Autodesk, Inc. CAD Lisp is not affiliated with or endorsed by Autodesk, Inc.
""")
    en_pages = sum(1 for u in URLS if not u.startswith("/ar/"))
    ar_pages = len(URLS) - en_pages
    print(f"Built {len(URLS)} pages ({en_pages} EN + {ar_pages} AR)")
    for zname, size in ZIPS:
        print(f"ZIP {zname} {size} bytes")

if __name__ == "__main__":
    build()
