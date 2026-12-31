#!/usr/bin/env python3
"""LispNest static store generator. Run: python3 build.py
Regenerates all HTML pages, sitemap.xml and robots.txt in this folder.
Edit PRODUCTS / ARTICLES below, then re-run. Downloads live in downloads/.
"""
import html, json, os, datetime

BASE = "https://lispnest.netlify.app"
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
   ("A preview sheet for every category", "Insert each block once in a labelled grid inside the library file. Anyone opening the file sees exactly what is inside before inserting anything, and the same sheet becomes your catalogue image. Every LispNest block pack ships this way."),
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
:root{--navy:#0b1f3a;--blue:#0e5aa8;--cyan:#19b5d6;--amber:#f5a623;--bg:#f4f7fb;--card:#fff;--ink:#16283f;--muted:#5b6b80;--line:#dbe5f0;--green:#12805c}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.65}
a{color:var(--blue);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
.topbar{background:var(--navy);color:#cfe3f5;font-size:.9rem}.topbar .wrap{display:flex;justify-content:space-between;gap:16px;padding-top:8px;padding-bottom:8px;flex-wrap:wrap}
header.site{background:linear-gradient(135deg,#0b1f3a,#0e4d8f);color:#fff}
header.site .wrap{display:flex;align-items:center;gap:28px;padding-top:18px;padding-bottom:18px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:12px;color:#fff;font-size:1.7rem;font-weight:800;letter-spacing:.3px}
.logo:hover{text-decoration:none}.logo .mark{width:44px;height:44px;border:2px solid var(--cyan);border-radius:10px;display:grid;place-items:center;color:var(--cyan)}
.logo small{display:block;font-size:.72rem;font-weight:600;color:#9fd8ea;letter-spacing:1.6px;text-transform:uppercase}
nav.main{display:flex;gap:20px;flex-wrap:wrap;margin-inline-start:auto}
nav.main a{color:#e8f3fc;font-weight:600}nav.main a:hover{color:var(--amber);text-decoration:none}
.cartbtn{background:var(--amber);color:#231600!important;padding:8px 16px;border-radius:999px;font-weight:800}
.hero{background:linear-gradient(135deg,#0b1f3a 0%,#0e4d8f 60%,#0a7ea4 100%);color:#fff;position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);background-size:36px 36px}
.hero .wrap{position:relative;padding:64px 20px 56px}
.hero h1{font-size:2.6rem;line-height:1.2;margin:0 0 14px;max-width:760px}
.hero p{font-size:1.15rem;color:#d7e9f7;max-width:720px;margin:0 0 26px}
.btn{display:inline-block;background:var(--amber);color:#231600;font-weight:800;padding:13px 26px;border-radius:10px;border:0;cursor:pointer;font-size:1rem}
.btn:hover{text-decoration:none;filter:brightness(1.06)}
.btn.ghost{background:transparent;color:#fff;border:2px solid rgba(255,255,255,.55);margin-inline-start:10px}
.btn.blue{background:var(--blue);color:#fff}.btn.green{background:var(--green);color:#fff}
.btn.small{padding:9px 18px;font-size:.95rem}
section.block{padding:44px 0 8px}
h1.sec,h2.sec{font-size:1.7rem;margin:0 0 6px}.sub{color:var(--muted);margin:0 0 22px;max-width:760px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;display:flex;flex-direction:column;gap:10px;box-shadow:0 2px 10px rgba(11,31,58,.05)}
.card .cover{height:120px;border-radius:12px;background:linear-gradient(135deg,#0e4d8f,#19b5d6);color:#fff;display:grid;place-items:center}
.card .cover .ic{width:54px;height:54px}
.card h3{margin:0;font-size:1.08rem;line-height:1.4}.card p{margin:0;color:var(--muted);font-size:.95rem;flex:1}
.badge{display:inline-block;font-size:.75rem;font-weight:800;letter-spacing:.6px;text-transform:uppercase;padding:3px 10px;border-radius:999px}
.badge.free{background:#e2f4ec;color:var(--green)}.badge.premium{background:#fdf0d7;color:#9a6700}.badge.cat{background:#e6f0fa;color:var(--blue)}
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
.prod .cover{height:220px;border-radius:14px;background:linear-gradient(135deg,#0e4d8f,#19b5d6);color:#fff;display:grid;place-items:center;margin-bottom:20px}
.prod .cover .ic{width:96px;height:96px}
.side .price{font-size:2rem}
.spec{width:100%;border-collapse:collapse;font-size:.95rem}.spec td{padding:8px 4px;border-bottom:1px solid var(--line)}.spec td:first-child{color:var(--muted);width:42%}
ul.feat{padding-inline-start:20px}ul.feat li{margin:6px 0}
.filters{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 22px}
.filters button{border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:8px 18px;font-weight:700;cursor:pointer;color:var(--ink)}
.filters button.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.search{width:100%;max-width:520px;padding:13px 18px;border:1.5px solid var(--line);border-radius:12px;font-size:1rem;margin:0 0 18px}
form.order{display:grid;gap:14px;max-width:640px}
form.order label{font-weight:700}
form.order input,form.order textarea,form.order select{width:100%;padding:12px 14px;border:1.5px solid var(--line);border-radius:10px;font-size:1rem;font-family:inherit}
footer.site{background:var(--navy);color:#cfe3f5;margin-top:56px}
footer.site .wrap{padding:40px 20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:26px}
footer.site a{color:#e8f3fc;display:block;margin:6px 0}
footer.site h4{color:#fff;margin:0 0 12px}
.legal{border-top:1px solid rgba(255,255,255,.15);font-size:.85rem;color:#9db8d2}
.legal .wrap{padding:16px 20px;display:block}
.toast{position:fixed;bottom:22px;inset-inline-end:22px;background:var(--navy);color:#fff;padding:14px 20px;border-radius:12px;box-shadow:0 8px 30px rgba(0,0,0,.25);display:none;z-index:50}
@media(max-width:820px){.prod{grid-template-columns:1fr}.hero h1{font-size:2rem}nav.main{margin-inline-start:0}}
"""

JS = """
function cart(){try{return JSON.parse(localStorage.getItem('lispnest_cart')||'[]')}catch(e){return[]}}
function saveCart(c){localStorage.setItem('lispnest_cart',JSON.stringify(c));paintCart()}
function paintCart(){var n=cart().length;document.querySelectorAll('.cartcount').forEach(function(e){e.textContent=n})}
function toast(m){var t=document.getElementById('toast');if(!t)return;t.textContent=m;t.style.display='block';setTimeout(function(){t.style.display='none'},2600)}
function addToCart(slug,name,price){var c=cart();if(c.some(function(i){return i.slug===slug})){toast('Already in your cart');return}c.push({slug:slug,name:name,price:price});saveCart(c);toast('Added to cart: '+name)}
document.addEventListener('DOMContentLoaded',function(){paintCart();
 var f=document.querySelectorAll('.filters button');
 f.forEach(function(b){b.addEventListener('click',function(){f.forEach(function(x){x.classList.remove('on')});b.classList.add('on');filterCards()})});
 var s=document.getElementById('search');if(s)s.addEventListener('input',filterCards);
});
function filterCards(){var on=document.querySelector('.filters button.on');var f=on?on.dataset.f:'all';
 var q=(document.getElementById('search')||{}).value||'';q=q.toLowerCase();
 document.querySelectorAll('[data-card]').forEach(function(c){
  var ok=(f==='all'||c.dataset.card.split(' ').indexOf(f)>-1)&&c.textContent.toLowerCase().indexOf(q)>-1;
  c.style.display=ok?'':'none';});}
"""

def page(path, title, desc, body, extra_head="", jsonld=None):
    url = BASE + path
    ld = f'<script type="application/ld+json">{json.dumps(jsonld)}</script>' if jsonld else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | LispNest</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="LispNest">
<meta property="og:title" content="{esc(title)} | LispNest">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og-cover.svg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta name="google-adsense-account" content="{ADSENSE}">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE}" crossorigin="anonymous"></script>
<style>{CSS}</style>
{ld}{extra_head}
</head>
<body>
<div class="topbar"><div class="wrap"><span>Free AutoLISP routines, blocks and plans — new resources added regularly</span><span dir="rtl" lang="ar">ليسبات وبلوكات ومخططات أوتوكاد مجانية ومدفوعة</span></div></div>
<header class="site"><div class="wrap">
<a class="logo" href="/"><span class="mark">{icon('layers')}</span><span>LispNest<small>AutoCAD Resources Store</small></span></a>
<nav class="main">
<a href="/shop/">Shop</a><a href="/lisp/">LISP</a><a href="/blocks/">Blocks</a><a href="/plans/">Plans</a>
<a href="/blog/">Tutorials</a><a href="/about/">About</a><a href="/contact/">Contact</a>
<a class="cartbtn" href="/cart/">Cart (<span class="cartcount">0</span>)</a>
</nav></div></header>
{body}
<footer class="site"><div class="wrap">
<div><h4>LispNest</h4><p>Original AutoLISP routines, block libraries and editable floor plans for engineers, architects and CAD drafters.</p></div>
<div><h4>Store</h4><a href="/lisp/free/">Free LISP routines</a><a href="/lisp/premium/">Premium LISP add-ons</a><a href="/blocks/free/">Free blocks</a><a href="/blocks/premium/">Premium blocks</a><a href="/plans/free/">Free plans</a><a href="/plans/premium/">Premium plans</a></div>
<div><h4>Learn</h4><a href="/blog/">Tutorials</a><a href="/faq/">FAQ</a><a href="/about/">About LispNest</a><a href="/contact/">Contact us</a></div>
<div><h4>Legal</h4><a href="/privacy-policy/">Privacy Policy</a><a href="/terms/">Terms of Use</a><a href="/refund-policy/">Refund Policy</a><a href="/license/">License</a><a href="/dmca/">Copyright / DMCA</a></div>
</div><div class="legal"><div class="wrap">© {datetime.date.today().year} LispNest. AutoCAD is a registered trademark or trademark of Autodesk, Inc., and/or its subsidiaries and/or affiliates in the USA and/or other countries. LispNest is not affiliated with, authorized by, endorsed by, or sponsored by Autodesk, Inc. Plans are design resources, not site-approved construction documents; always have work reviewed by a licensed engineer under your local codes.</div></div></footer>
<div class="toast" id="toast"></div>
<script>{JS}</script>
</body></html>"""

def adslot():
    return '<div class="adslot" aria-label="Advertisement">Advertisement</div>'

def price_html(p):
    if p["tier"] == "free":
        return '<span class="price free">Free</span>'
    return f'<span class="price">${p["price"]}</span>'

def card(p):
    return f"""<div class="card" data-card="{p['cat']} {p['tier']}">
<div class="cover">{icon(p['icon'])}</div>
<div class="row"><span class="badge cat">{CATSHORT[p['cat']]}</span><span class="badge {p['tier']}">{'Free' if p['tier']=='free' else 'Premium'}</span></div>
<h3><a href="/product/{p['slug']}/">{esc(p['name'])}</a></h3>
<p>{esc(p['short'])}</p>
<div class="row">{price_html(p)}<a class="btn blue small" href="/product/{p['slug']}/">{'Download' if p['tier']=='free' else 'View details'}</a></div>
</div>"""

def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return path

URLS = []
def emit(path, title, desc, body, jsonld=None):
    write(path.rstrip("/") + "/index.html" if path != "/" else "/index.html",
          page(path, title, desc, body, jsonld=jsonld))
    URLS.append(path)

def crumbs(items):
    return '<div class="wrap"><p class="crumbs">' + " &rsaquo; ".join(
        f'<a href="{u}">{esc(t)}</a>' if u else esc(t) for t, u in items) + "</p></div>"

def build():
    free = [p for p in PRODUCTS if p["tier"] == "free"]
    premium = [p for p in PRODUCTS if p["tier"] == "premium"]

    # ---- home ----
    cats_html = "".join(f"""<div class="catcard">{icon({'lisp':'layers','blocks':'blocks','plans':'plan'}[c])}
<h3>{CATS[c][0]}</h3><p>{CATS[c][2]}</p>
<a class="pill" href="/{c}/free/">Free {c}</a><a class="pill" href="/{c}/premium/">Premium {c}</a></div>""" for c in CATS)
    body = f"""
<div class="hero"><div class="wrap">
<h1>AutoLISP routines, blocks and floor plans that save engineering hours</h1>
<p>LispNest is a specialist store for people who draft with AutoCAD software: original free LISP routines you can download today, clean metric block libraries, editable floor plans, and premium tools built from real project work.</p>
<a class="btn" href="/shop/">Browse the store</a><a class="btn ghost" href="/lisp/free/">Get free LISP routines</a>
</div></div>
<section class="block"><div class="wrap"><h2 class="sec">Shop by category</h2>
<p class="sub">Every category has a free section with real downloadable files and a premium section for professional tools and collections.</p>
<div class="cats">{cats_html}</div></div></section>
<div class="wrap">{adslot()}</div>
<section class="block"><div class="wrap"><h2 class="sec">Free downloads, ready today</h2>
<p class="sub">No account, no unlock tricks: one clearly labelled download button on each product page.</p>
<div class="grid">{''.join(card(p) for p in free)}</div></div></section>
<section class="block"><div class="wrap"><h2 class="sec">Premium tools and collections</h2>
<p class="sub">Professional add-ons, larger libraries and design services. Join the waiting list or place an order request; we confirm price and delivery before any payment.</p>
<div class="grid">{''.join(card(p) for p in premium)}</div></div></section>
<div class="wrap">{adslot()}</div>
<section class="block"><div class="wrap"><h2 class="sec">Learn while you download</h2>
<p class="sub">Original tutorials on dimension styles, plot scales, layer standards and clean DWG delivery.</p>
<div class="grid">{''.join(f'<div class="card"><h3><a href="/blog/{a["slug"]}/">{esc(a["title"])}</a></h3><p>{esc(a["desc"])}</p><a href="/blog/{a["slug"]}/">Read tutorial</a></div>' for a in ARTICLES[:3])}</div>
</div></section>"""
    emit("/", "AutoLISP Routines, Blocks and Floor Plans Store",
         "Download original free AutoLISP routines, metric AutoCAD block libraries and editable floor plans. Premium LISP add-ons, block packs and villa plans for engineers and drafters.",
         body, jsonld={"@context": "https://schema.org", "@type": "WebSite", "name": "LispNest", "url": BASE + "/"})

    # ---- shop ----
    body = f"""{crumbs([('Home','/'),('Shop',None)])}
<section class="block"><div class="wrap"><h1 class="sec">All products</h1>
<p class="sub">Filter by category or free/premium, or search by name, command or keyword.</p>
<input class="search" id="search" type="search" placeholder="Search products, commands, blocks, plans..." aria-label="Search products">
<div class="filters">
<button class="on" data-f="all">All</button><button data-f="free">Free</button><button data-f="premium">Premium</button>
<button data-f="lisp">LISP</button><button data-f="blocks">Blocks</button><button data-f="plans">Plans</button></div>
<div class="grid">{''.join(card(p) for p in PRODUCTS)}</div></div></section>
<div class="wrap">{adslot()}</div>"""
    emit("/shop/", "Shop All AutoCAD Resources",
         "Browse every LispNest product: free and premium AutoLISP routines, block libraries and floor plans.",
         body)

    # ---- category + tier pages ----
    for c, (title, ar, desc) in CATS.items():
        items = [p for p in PRODUCTS if p["cat"] == c]
        body = f"""{crumbs([('Home','/'),(title,None)])}
<section class="block"><div class="wrap"><h1 class="sec">{title}</h1>
<p class="sub">{desc} <span class="ar" dir="rtl" lang="ar">{ar}</span></p>
<p><a class="pill" href="/{c}/free/">Free section</a><a class="pill" href="/{c}/premium/">Premium section</a></p>
<div class="grid">{''.join(card(p) for p in items)}</div></div></section>
<div class="wrap">{adslot()}</div>"""
        emit(f"/{c}/", title, desc, body)
        for tier in ("free", "premium"):
            titems = [p for p in items if p["tier"] == tier]
            tlabel = "Free" if tier == "free" else "Premium"
            body = f"""{crumbs([('Home','/'),(title,f'/{c}/'),(tlabel,None)])}
<section class="block"><div class="wrap"><h1 class="sec">{tlabel} {title}</h1>
<p class="sub">{'Real files, free to download and use in your work under the LispNest license.' if tier=='free' else 'Professional tools and collections. Order requests are confirmed by email with price and delivery details before any payment.'}</p>
<div class="grid">{''.join(card(p) for p in titems)}</div></div></section>
<div class="wrap">{adslot()}</div>"""
            emit(f"/{c}/{tier}/", f"{tlabel} {title}",
                 f"{tlabel} {title.lower()} at LispNest. {desc}", body)

    # ---- product pages ----
    for p in PRODUCTS:
        related = [q for q in PRODUCTS if q["cat"] == p["cat"] and q["slug"] != p["slug"]][:3]
        if p["tier"] == "free":
            action = f'<a class="btn green" href="/{p["file"]}" download>Download free file</a>'
            note = "Free download. No account needed. Please test on a copy of your drawing first."
        elif p.get("status") == "order":
            action = f"""<button class="btn" onclick="addToCart('{p['slug']}','{esc(p['name'])}',{p['price']})">Add to cart</button>
<p><a href="/checkout/">Go to checkout / order form</a></p>"""
            note = "Order request: we confirm scope, price and delivery time by email before any payment is made."
        else:
            action = f"""<button class="btn" onclick="addToCart('{p['slug']}','{esc(p['name'])}',{p['price']})">Join waiting list</button>
<p><a href="/checkout/">Send waiting-list request</a></p>"""
            note = "In preparation. Join the waiting list and we will email you at launch; no payment is taken now."
        feats = "".join(f"<li>{esc(f)}</li>" for f in p["features"])
        body = f"""{crumbs([('Home','/'),(CATS[p['cat']][0],f"/{p['cat']}/"),(p['name'],None)])}
<div class="wrap"><div class="prod">
<div class="main"><div class="cover">{icon(p['icon'])}</div>
<h1>{esc(p['name'])}</h1>
<p>{esc(p['short'])}</p>
<p class="ar" dir="rtl" lang="ar">{esc(p['ar'])}</p>
<h2>What it does</h2><ul class="feat">{feats}</ul>
<h2>How to use it</h2><p>{esc(p['usage'])}</p>
<h2>License and safety</h2>
<p>Original LispNest work, supplied under the <a href="/license/">LispNest license</a>: use it in your own and client drawings; do not resell, redistribute or re-upload the files themselves. Routines never save your drawing automatically, and destructive actions ask for confirmation. Always test on a copy of a drawing before production use, and keep your own backups.</p>
</div>
<aside class="side">
<div class="row"><span class="badge {p['tier']}">{'Free' if p['tier']=='free' else 'Premium'}</span><span class="badge cat">{CATS[p['cat']][0]}</span></div>
<p>{price_html(p)}</p>
{action}
<p class="ar">{note}</p>
<table class="spec">
<tr><td>Command / format</td><td>{esc(p.get('command',''))}</td></tr>
<tr><td>Version</td><td>{esc(p.get('version',''))}</td></tr>
<tr><td>Units</td><td>Metres (where applicable)</td></tr>
<tr><td>Compatibility</td><td>AutoCAD software with AutoLISP support (Windows); DXF files open in most CAD software</td></tr>
<tr><td>Delivery</td><td>{'Instant download' if p['tier']=='free' else 'Email delivery after confirmed order'}</td></tr>
</table>
</aside></div>
{adslot()}
<section class="block"><h2 class="sec">Related products</h2>
<div class="grid">{''.join(card(q) for q in related)}</div></section>
</div>"""
        emit(f"/product/{p['slug']}/", p["name"], p["short"], body,
             jsonld={"@context": "https://schema.org", "@type": "Product", "name": p["name"],
                     "description": p["short"], "brand": {"@type": "Brand", "name": "LispNest"},
                     "offers": {"@type": "Offer", "price": str(p["price"]), "priceCurrency": "USD",
                                "availability": "https://schema.org/InStock" if p["tier"] == "free" else "https://schema.org/PreOrder"}})

    # ---- blog ----
    body = f"""{crumbs([('Home','/'),('Tutorials',None)])}
<section class="block"><div class="wrap"><h1 class="sec">AutoCAD Tutorials</h1>
<p class="sub">Original, practical guides written from real drafting and engineering work: dimension styles, plot scales, blocks, layers and clean delivery.</p>
<div class="grid">{''.join(f'<div class="card"><h3><a href="/blog/{a["slug"]}/">{esc(a["title"])}</a></h3><p>{esc(a["desc"])}</p><p class="ar" dir="rtl" lang="ar">{esc(a["ar"])}</p><a href="/blog/{a["slug"]}/">Read tutorial</a></div>' for a in ARTICLES)}</div>
</div></section><div class="wrap">{adslot()}</div>"""
    emit("/blog/", "AutoCAD Tutorials and Guides",
         "Original tutorials on AutoLISP, dimension styles, plot scale text height, block libraries, layer standards and pre-delivery DWG checks.", body)
    for a in ARTICLES:
        sections = "".join(f"<h2>{esc(h)}</h2><p>{esc(t)}</p>" for h, t in a["body"])
        mid = len(a["body"]) // 2
        parts = [f"<h2>{esc(h)}</h2><p>{esc(t)}</p>" for h, t in a["body"]]
        content = "".join(parts[:mid]) + adslot() + "".join(parts[mid:])
        body = f"""{crumbs([('Home','/'),('Tutorials','/blog/'),(a['title'],None)])}
<div class="wrap"><article class="post"><h1>{esc(a['title'])}</h1>
<p class="ar" dir="rtl" lang="ar">{esc(a['ar'])}</p>{content}
<p><a href="/lisp/free/">Download free LISP routines</a> · <a href="/shop/">Browse the store</a></p>
</article></div>"""
        emit(f"/blog/{a['slug']}/", a["title"], a["desc"], body,
             jsonld={"@context": "https://schema.org", "@type": "Article", "headline": a["title"],
                     "description": a["desc"], "author": {"@type": "Organization", "name": "LispNest"},
                     "datePublished": TODAY})

    # ---- static pages ----
    pages = [
     ("/about/", "About LispNest", "What LispNest is, who it serves, and how its original AutoLISP routines, blocks and plans are made and checked.",
      """<h1>About LispNest</h1>
<p>LispNest is a specialist store for engineers, architects and CAD drafters who work with AutoCAD software. It publishes original AutoLISP routines, clean metric block libraries and editable floor plans, in free and premium sections, together with practical tutorials written from real project work.</p>
<p>Every routine here is written for a real drafting problem — dimension control, counting, layer discipline, text cleanup, quantity checks — and is built to professional safety rules: only the objects you select are touched, destructive actions ask for confirmation, work is grouped into a single UNDO step, and your drawing is never saved automatically. Block libraries are drawn in metres with consistent layers, and plans are editable files with clean dimensions, not locked images.</p>
<p>LispNest grows every week: new free routines, larger premium packs and new tutorials. If there is a repetitive AutoCAD task eating your hours, tell us through the contact page — it may become the next routine.</p>"""),
     ("/contact/", "Contact LispNest", "Contact LispNest for product support, custom LISP requests, plan orders and licensing questions.",
      """<h1>Contact LispNest</h1>
<p>Questions about a product, a custom AutoLISP request, a plan order or licensing? Send the form below and we will reply by email. For product support, include the product name, your AutoCAD version and what happened, step by step.</p>
<form class="order" name="contact" method="POST" data-netlify="true" action="/thanks/">
<input type="hidden" name="form-name" value="contact">
<label>Your name<input name="name" required></label>
<label>Email<input type="email" name="email" required></label>
<label>Subject<input name="subject" required></label>
<label>Message<textarea name="message" rows="6" required></textarea></label>
<button class="btn blue" type="submit">Send message</button></form>"""),
     ("/faq/", "Frequently Asked Questions", "How downloads, premium orders, licensing, compatibility and support work at LispNest.",
      """<h1>Frequently Asked Questions</h1>
<h2>Are the free files really free?</h2><p>Yes. Free routines, blocks and sample plans download directly from their product pages with no account and no unlock steps. They are licensed for use in your own and client work; you may not resell or re-upload the files themselves.</p>
<h2>How do premium orders work?</h2><p>Add premium items to the cart and send the checkout/order form. We confirm availability, final price and delivery time by email before any payment. Digital files are then delivered by email with the license terms. Products marked in preparation are waiting-list only; no payment is taken for them now.</p>
<h2>Which AutoCAD versions are supported?</h2><p>LISP routines need AutoCAD software with AutoLISP support on Windows (full AutoCAD, and AutoCAD LT from the 2024 release). DXF block and plan files open in most CAD software. Each product page states its command and format.</p>
<h2>Are plans ready for construction?</h2><p>No. Plans are editable design resources. Foundations, structure, services, permits and local code compliance must be designed and approved by a licensed engineer in your country before construction.</p>
<h2>Can you write a custom routine for my office?</h2><p>Yes — describe the repetitive task through the contact page, with a sample drawing if possible, and we will reply with feasibility, price and time.</p>"""),
     ("/privacy-policy/", "Privacy Policy", "How LispNest handles contact and order data, cookies, and Google AdSense advertising cookies and opt-out choices.",
      """<h1>Privacy Policy</h1>
<p>Last updated: """ + TODAY + """</p>
<h2>Data we collect</h2><p>LispNest is a static website. We collect only what you send us through the contact and order forms: your name, email address, order details and message. Form submissions are processed by our hosting provider (Netlify) and used solely to reply, confirm orders and deliver products. We do not sell personal data.</p>
<h2>Cookies and advertising</h2><p>Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits to this site and/or other sites on the Internet. You may opt out of personalised advertising by visiting Google Ads Settings (adssettings.google.com). You can also control cookies through your browser settings; disabling cookies may affect cart storage, which uses your browser's local storage only on your device.</p>
<h2>Analytics and logs</h2><p>Our hosting provider may keep standard server logs (IP address, browser type, pages requested) for security and operation. We use aggregate information to understand which resources are useful.</p>
<h2>Your rights</h2><p>You may ask us to correct or delete the personal data you sent us by writing through the contact page. We respond within a reasonable time.</p>"""),
     ("/terms/", "Terms of Use", "Terms for using LispNest, its downloads, premium orders and design resources.",
      """<h1>Terms of Use</h1>
<p>By using LispNest you agree to these terms. Products are digital files and design resources supplied under the LispNest license. Free and premium files may be used in your own and client drawings; the files themselves may not be resold, redistributed, re-uploaded or bundled into other products.</p>
<p>Software routines are supplied as-is. Test them on a copy of a drawing before production use and keep your own backups; to the maximum extent permitted by law, LispNest is not liable for data loss arising from use of the files. Plans are not site-approved construction documents: structural design, services, permits and code compliance remain the responsibility of a licensed engineer in your jurisdiction.</p>
<p>Prices are in US dollars. Premium orders are confirmed by email with final price and delivery details before payment. We may update these terms; the version on this page applies.</p>"""),
     ("/refund-policy/", "Refund Policy", "Refunds for digital downloads, premium products and design services at LispNest.",
      """<h1>Refund Policy</h1>
<p>Free products carry no charge and therefore no refund. For premium digital files, if a file is defective, will not open, or materially does not match its product description, contact us within 14 days of delivery and we will repair, replace or refund it. Because digital files cannot be returned, refunds are not offered for change of mind after successful delivery and download.</p>
<p>For the custom plan design service, the deposit covers design work started; if we cannot deliver the agreed scope, the undelivered portion is refunded. Waiting-list requests involve no payment and can be withdrawn at any time.</p>"""),
     ("/license/", "License", "The LispNest license for free and premium routines, blocks and plans.",
      """<h1>LispNest License</h1>
<p>When you download or buy a LispNest product you receive a non-exclusive license, not ownership of the copyright.</p>
<ul class="feat">
<li>You may use routines, blocks and plans in your own drawings and in client project drawings, including commercial work.</li>
<li>You may modify files for your own projects.</li>
<li>You may not resell, redistribute, re-upload, share or bundle the original files, free or premium, whether modified or not.</li>
<li>Free does not mean public domain; the same redistribution limits apply.</li>
<li>Plans must be reviewed and adapted by a licensed engineer under your local codes before construction.</li>
</ul>"""),
     ("/dmca/", "Copyright and DMCA", "How to report copyright concerns about content on LispNest.",
      """<h1>Copyright / DMCA</h1>
<p>LispNest publishes original routines, blocks and plans. If you believe content on this site infringes your copyright, send a notice through the contact page identifying the work, the exact URL, your contact details and a statement that you are the rights holder or authorised to act for them. We review notices promptly and remove infringing material where the claim is established.</p>"""),
     ("/thanks/", "Thank You", "Your message or order request has been received by LispNest.",
      """<h1>Thank you</h1><p>Your message has been received. We reply by email, usually within two working days. Meanwhile, browse the <a href="/lisp/free/">free LISP routines</a> or the <a href="/blog/">tutorials</a>.</p>"""),
    ]
    for path, title, desc, content in pages:
        emit(path, title, desc, f'<div class="wrap"><div class="page">{content}</div></div>{adslot()}')

    # ---- cart + checkout ----
    body = f"""{crumbs([('Home','/'),('Cart',None)])}
<div class="wrap"><div class="page"><h1>Your cart</h1>
<div id="cartitems"></div>
<p id="carttotal" style="font-weight:800;font-size:1.2rem"></p>
<p><a class="btn" href="/checkout/">Continue to checkout / order form</a>
<a class="btn blue" href="/shop/">Continue shopping</a></p>
<p class="ar">Premium orders are confirmed by email with final price and delivery details before any payment. Waiting-list items are not charged now.</p>
</div></div>
<script>
function renderCart(){{var c=cart();var box=document.getElementById('cartitems');
if(!c.length){{box.innerHTML='<p>Your cart is empty. Free products download directly from their pages.</p>';document.getElementById('carttotal').textContent='';return}}
box.innerHTML=c.map(function(i,idx){{return '<div class="row" style="border-bottom:1px solid #dbe5f0;padding:12px 0"><span><a href="/product/'+i.slug+'/">'+i.name+'</a></span><span>$'+i.price+' <button onclick="removeItem('+idx+')" style="margin-inline-start:10px">Remove</button></span></div>'}}).join('');
var t=c.reduce(function(s,i){{return s+i.price}},0);
document.getElementById('carttotal').textContent='Total (to confirm by email): $'+t;}}
function removeItem(idx){{var c=cart();c.splice(idx,1);saveCart(c);renderCart()}}
document.addEventListener('DOMContentLoaded',renderCart);
</script>"""
    emit("/cart/", "Cart", "Your LispNest cart for premium routines, block packs, plans and design services.", body)

    body = f"""{crumbs([('Home','/'),('Checkout',None)])}
<div class="wrap"><div class="page"><h1>Checkout / order request</h1>
<p>Send your order or waiting-list request below. We confirm availability, final price, payment method and delivery time by email <strong>before</strong> any payment. Digital products are delivered by email after payment confirmation.</p>
<form class="order" name="order" method="POST" data-netlify="true" action="/thanks/">
<input type="hidden" name="form-name" value="order">
<label>Your name<input name="name" required></label>
<label>Email<input type="email" name="email" required></label>
<label>Country<input name="country"></label>
<label>Items you want (your cart is attached automatically)<textarea name="items" id="orderitems" rows="4" required></textarea></label>
<label>Notes (plot details for custom plans, questions, waiting list)<textarea name="notes" rows="5"></textarea></label>
<button class="btn" type="submit">Send order request</button></form>
</div></div>
<script>
document.addEventListener('DOMContentLoaded',function(){{var c=cart();
if(c.length)document.getElementById('orderitems').value=c.map(function(i){{return i.name+' - $'+i.price}}).join('\\n');}});
</script>"""
    emit("/checkout/", "Checkout and Order Request",
         "Order premium LispNest products or join a waiting list. Confirmation by email before any payment.", body)

    # ---- 404, ads.txt, robots, sitemap, assets ----
    write("/404.html", page("/404.html", "Page Not Found",
          "The page you requested was not found on LispNest.",
          '<div class="wrap"><div class="page"><h1>Page not found</h1><p>The page may have moved. Browse the <a href="/shop/">store</a> or the <a href="/blog/">tutorials</a>.</p></div></div>'))
    write("/googlefe9bc722bcac536c.html", "google-site-verification: googlefe9bc722bcac536c.html\n")
    write("/ads.txt", f"google.com, {ADSENSE.replace('ca-','')}, DIRECT, f08c47fec0942fa0\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    urls = "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in URLS)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("/assets/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b1f3a"/><path d="M32 12l18 10-18 10-18-10 18-10z" fill="none" stroke="#19b5d6" stroke-width="4"/><path d="M14 34l18 10 18-10" fill="none" stroke="#f5a623" stroke-width="4"/></svg>')
    write("/assets/og-cover.svg", '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630"><rect width="1200" height="630" fill="#0b1f3a"/><text x="80" y="280" font-family="Arial" font-size="110" font-weight="bold" fill="#ffffff">LispNest</text><text x="84" y="360" font-family="Arial" font-size="44" fill="#9fd8ea">AutoLISP Routines · Blocks · Floor Plans</text></svg>')
    write("/netlify.toml", '[build]\n  publish = "."\n\n[[headers]]\n  for = "/ads.txt"\n  [headers.values]\n    Content-Type = "text/plain"\n')
    write("/README.md", f"""# LispNest

AutoCAD resources store: original AutoLISP routines, block libraries and editable floor plans, free and premium.

- Live site: {BASE}
- Regenerate pages: `python3 build.py` (edit PRODUCTS / ARTICLES in build.py, then re-run and commit)
- Free downloads live in `downloads/`; premium files are never committed to this repository.
- AdSense publisher: {ADSENSE} (ads.txt at site root)

AutoCAD is a trademark of Autodesk, Inc. LispNest is not affiliated with or endorsed by Autodesk, Inc.
""")
    print(f"Built {len(URLS)} pages")

if __name__ == "__main__":
    build()
