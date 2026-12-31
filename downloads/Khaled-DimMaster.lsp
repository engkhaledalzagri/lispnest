;;; =====================================================================
;;; Khaled-DimMaster.lsp  -  Dimension Control Add-on  v1.0.0
;;; Eng. Khaled Al-Zeqri  |  AutoCAD 2022-2026 (Windows)  |  AutoLISP + DCL
;;;
;;; COMMANDS
;;;   KDIM        Main command. Select any part of the plan (window,
;;;               crossing, pickfirst, or type ALL). ONLY DIMENSION
;;;               objects inside that selection are taken; every other
;;;               object is ignored. A control dialog then lets you:
;;;                 - apply an existing dimension style (from the drawing)
;;;                 - create a NEW dimension style copied from a base style
;;;                 - move dimensions to an existing layer
;;;                 - create a NEW dedicated layer (with colour) for them
;;;                 - enlarge / shrink for printing (overall factor, plus
;;;                   extra text and arrow factors, with % presets)
;;;                 - set decimal precision
;;;                 - DELETE the selected dimensions (with confirmation)
;;;                 - or only select/grip them without changing anything
;;;   DIMMASTER   Same as KDIM.
;;;   KDIMHELP    Short help on the command line.
;;;
;;; SAFETY / ACCURACY RULES BUILT IN
;;;   - Only DIMENSION entities in the CURRENT space are ever touched.
;;;   - Dimension values and manually overridden text are never changed.
;;;   - A new style is a faithful copy of the chosen base style with only
;;;     DIMSCALE / DIMTXT / DIMASZ / DIMDEC adjusted. No invented values.
;;;   - Applying an existing style + size factors writes per-dimension
;;;     overrides, so other dimensions using that style are NOT affected.
;;;   - Dimensions on locked layers are skipped and reported, never forced.
;;;   - Annotative dimensions (scale factor 0) are skipped for overall
;;;     scaling and reported; their annotation scale governs them.
;;;   - The whole operation is one UNDO group. Nothing is ever saved.
;;;   - Invalid names / factors are rejected inside the dialog before
;;;     anything in the drawing is modified.
;;;
;;; The dialog is in English on purpose: this file is pure ASCII so it can
;;; never be corrupted by ANSI_1256 / encoding problems. A full Arabic
;;; guide (guide file supplied with this add-on) explains every control.
;;; =====================================================================

(vl-load-com)

(setq *kdm-version* "1.0.0"
      *kdm-doc*     nil
      *kdm-dims*    nil        ; list of dimension enames
      *kdm-ss*      nil        ; selection set of those dimensions
      *kdm-styles*  nil        ; dimstyle names shown in dialog
      *kdm-layers*  nil        ; layer names shown in dialog
      *kdm-opts*    nil        ; options read from dialog (assoc list)
      *kdm-old-echo* nil)

;;; ------------------------- small helpers -------------------------

(defun kdm:doc ()
  (if (not *kdm-doc*)
    (setq *kdm-doc*
      (vla-get-ActiveDocument (vlax-get-acad-object))))
  *kdm-doc*)

(defun kdm:trim (s)
  (if s (vl-string-trim " \t\r\n" s) ""))

(defun kdm:dxf (code ed)
  (cdr (assoc code ed)))

(defun kdm:valid-name-p (name / bad i ch ok)
  ;; AutoCAD symbol names may not contain  < > / \ " : ; ? * | , = `
  (setq bad "<>/\\\":;?*|,=`" i 1 ok T)
  (if (or (= name "") (> (strlen name) 255))
    (setq ok nil))
  (while (and ok (<= i (strlen name)))
    (setq ch (substr name i 1))
    (if (vl-string-search ch bad)
      (setq ok nil))
    (setq i (1+ i)))
  ok)

(defun kdm:parse-factor (s / i ch digits dots invalid val)
  ;; Strict positive decimal, range 0.10 .. 10.00 (run twice if more).
  (setq s (kdm:trim s) i 1 digits 0 dots 0 invalid nil)
  (while (<= i (strlen s))
    (setq ch (substr s i 1))
    (cond
      ((vl-string-search ch "0123456789") (setq digits (1+ digits)))
      ((= ch ".") (setq dots (1+ dots)))
      (T (setq invalid T)))
    (setq i (1+ i)))
  (if (and (not invalid) (> digits 0) (<= dots 1))
    (progn
      (setq val (atof s))
      (if (and (>= val 0.10) (<= val 10.0)) val nil))
    nil))

(defun kdm:table-names (table exclude-dollar / item name out)
  ;; All symbol names except xref-dependent ones (containing "|").
  ;; Dimension sub-styles (containing "$") can be excluded too.
  (setq item (tblnext table T) out nil)
  (while item
    (setq name (cdr (assoc 2 item)))
    (if (and name
             (not (vl-string-search "|" name))
             (or (not exclude-dollar)
                 (not (vl-string-search "$" name))))
      (setq out (cons name out)))
    (setq item (tblnext table)))
  (if out (acad_strlsort out) nil))

(defun kdm:layer-locked-p (name / item)
  (setq item (tblsearch "LAYER" name))
  (and item
       (= (logand (cond ((cdr (assoc 70 item))) (0)) 4) 4)))

(defun kdm:style-values (name / ed fallback)
  ;; Returns (DIMSCALE DIMTXT DIMASZ) of a dimension style.
  (setq ed (if (and name (tblobjname "DIMSTYLE" name))
             (entget (tblobjname "DIMSTYLE" name))))
  (setq fallback (if (= (getvar "MEASUREMENT") 1) 2.5 0.18))
  (list (cond ((kdm:dxf 40 ed)) (1.0))
        (cond ((kdm:dxf 140 ed)) (fallback))
        (cond ((kdm:dxf 41 ed)) (fallback))))

(defun kdm:set-group (code val ed)
  (if (assoc code ed)
    (subst (cons code val) (assoc code ed) ed)
    (append ed (list (cons code val)))))

(defun kdm:remove-groups (codes ed / out pair)
  (foreach pair ed
    (if (not (member (car pair) codes))
      (setq out (cons pair out))))
  (reverse out))

(defun kdm:confirm (msg / ans)
  (initget "Yes No")
  (setq ans (getkword (strcat "\n" msg " [Yes/No] <No>: ")))
  (= ans "Yes"))

;;; ------------------- create style / layer -------------------

(defun kdm:create-style (new-name base-name fo ft fa prec / ed vals scale)
  ;; Faithful copy of the base style record; only the four size /
  ;; precision groups are adjusted. Active style and DIM* variables
  ;; of the drawing are never touched.
  (setq ed    (entget (tblobjname "DIMSTYLE" base-name))
        vals  (kdm:style-values base-name)
        scale (car vals))
  (if (<= scale 0.0) (setq scale 1.0)) ; annotative base: start from 1
  (setq ed (kdm:remove-groups '(-1 105 330 102 360) ed))
  (setq ed (kdm:set-group 2   new-name        ed))
  (setq ed (kdm:set-group 70  0               ed))
  (setq ed (kdm:set-group 40  (* scale fo)    ed)) ; DIMSCALE
  (setq ed (kdm:set-group 140 (* (cadr vals) ft)  ed)) ; DIMTXT
  (setq ed (kdm:set-group 41  (* (caddr vals) fa) ed)) ; DIMASZ
  (if prec
    (setq ed (kdm:set-group 271 prec ed)))         ; DIMDEC
  (entmake ed)
  (tblsearch "DIMSTYLE" new-name))

(defun kdm:create-layer (name color / obj result)
  (setq result
    (vl-catch-all-apply
      '(lambda ()
         (setq obj (vla-Add (vla-get-Layers (kdm:doc)) name))
         (if (and color (> color 0))
           (vla-put-Color obj color))
         obj)))
  (if (vl-catch-all-error-p result) nil result))

(defun kdm:clear-overrides (ename / ed)
  ;; Deletes the ACAD/DSTYLE xdata = all per-dimension style overrides.
  ;; Annotative data (AcadAnnotative) and associativity are untouched.
  (setq ed (entget ename '("ACAD")))
  (if (assoc -3 ed)
    (entmod (subst (list -3 (list "ACAD")) (assoc -3 ed) ed))
    T))

;;; ------------------- collect dimensions -------------------

(defun kdm:friendly-type (objname)
  (cond
    ((= objname "AcadDimAligned")       "Aligned")
    ((= objname "AcadDimRotated")       "Linear/Rotated")
    ((= objname "AcadDimAngular")       "Angular")
    ((= objname "AcadDim3PointAngular") "Angular-3pt")
    ((= objname "AcadDimDiametric")     "Diameter")
    ((= objname "AcadDimRadial")        "Radius")
    ((= objname "AcadDimRadialLarge")   "Jogged radius")
    ((= objname "AcadDimOrdinate")      "Ordinate")
    ((= objname "AcadDimArcLength")     "Arc length")
    (T objname)))

(defun kdm:count-type (name alist / pair)
  (if (setq pair (assoc name alist))
    (subst (cons name (1+ (cdr pair))) pair alist)
    (cons (cons name 1) alist)))

(defun kdm:collect (ss / i e ed total dims other locked manual types
                        space txt objname)
  ;; Filters the raw selection down to DIMENSIONs in the current space.
  (setq i 0 total (sslength ss) dims 0 other 0 locked 0 manual 0
        types nil space (getvar "CTAB")
        *kdm-dims* nil *kdm-ss* (ssadd))
  (repeat total
    (setq e (ssname ss i) i (1+ i) ed (entget e))
    (if (and (= (kdm:dxf 0 ed) "DIMENSION")
             (or (not (kdm:dxf 410 ed)) (= (kdm:dxf 410 ed) space)))
      (progn
        (setq dims (1+ dims)
              *kdm-dims* (cons e *kdm-dims*))
        (ssadd e *kdm-ss*)
        (if (kdm:layer-locked-p (kdm:dxf 8 ed))
          (setq locked (1+ locked)))
        (setq txt (kdm:dxf 1 ed))
        (if (and txt (/= txt "") (/= txt "<>"))
          (setq manual (1+ manual)))
        (setq objname
          (vl-catch-all-apply
            '(lambda () (vla-get-ObjectName (vlax-ename->vla-object e)))))
        (setq types
          (kdm:count-type
            (kdm:friendly-type
              (if (vl-catch-all-error-p objname) "Dimension" objname))
            types)))
      (setq other (1+ other))))
  (setq *kdm-dims* (reverse *kdm-dims*))
  (list (cons 'total total) (cons 'dims dims) (cons 'other other)
        (cons 'locked locked) (cons 'manual manual)
        (cons 'types types)))

(defun kdm:types-string (types / out pair)
  (setq out "")
  (foreach pair (reverse types)
    (setq out (strcat out (if (= out "") "" ", ")
                      (car pair) " " (itoa (cdr pair)))))
  out)

(defun kdm:highlight (on / e)
  (foreach e *kdm-dims*
    (if (entget e)
      (redraw e (if on 3 4)))))

;;; ------------------------- dialog (DCL) -------------------------

(defun kdm:dcl-lines ()
  (list
    "kdm_main : dialog {"
    "  label = \"Khaled DimMaster - Dimension Control\";"
    "  : text { key = \"kdm_summary1\"; label = \"\"; width = 82; }"
    "  : text { key = \"kdm_summary2\"; label = \"\"; width = 82; }"
    "  : boxed_radio_column {"
    "    label = \"Action\";"
    "    : radio_button { key = \"kdm_act_apply\";"
    "      label = \"Apply the changes below to the selected dimensions only\";"
    "      value = \"1\"; }"
    "    : radio_button { key = \"kdm_act_delete\";"
    "      label = \"DELETE the selected dimensions (confirmation required)\"; }"
    "    : radio_button { key = \"kdm_act_select\";"
    "      label = \"Select / grip the dimensions only (change nothing)\"; }"
    "  }"
    "  : boxed_column {"
    "    label = \"Dimension style\";"
    "    : popup_list { key = \"kdm_style\"; width = 78;"
    "      label = \"Apply existing style / base for new style:\"; }"
    "    : edit_box { key = \"kdm_newstyle\"; edit_width = 44;"
    "      label = \"OR create NEW style named:\"; }"
    "    : toggle { key = \"kdm_clearovr\"; value = \"1\";"
    "      label = \"Clear old per-dimension overrides when a style is applied/created\"; }"
    "  }"
    "  : boxed_column {"
    "    label = \"Layer\";"
    "    : popup_list { key = \"kdm_layer\"; width = 78;"
    "      label = \"Move to existing layer:\"; }"
    "    : edit_box { key = \"kdm_newlayer\"; edit_width = 44;"
    "      label = \"OR create NEW layer named:\"; }"
    "    : popup_list { key = \"kdm_color\"; width = 78;"
    "      label = \"Colour for the NEW layer:\"; }"
    "  }"
    "  : boxed_column {"
    "    label = \"Size for printing  (1.00 = no change, allowed 0.10 to 10.00)\";"
    "    : row {"
    "      : edit_box { key = \"kdm_overall\"; label = \"Overall x\";"
    "        edit_width = 9; }"
    "      : edit_box { key = \"kdm_textf\"; label = \"Text extra x\";"
    "        edit_width = 9; }"
    "      : edit_box { key = \"kdm_arrowf\"; label = \"Arrow extra x\";"
    "        edit_width = 9; }"
    "    }"
    "    : row {"
    "      : text { label = \"Overall presets:\"; }"
    "      : button { key = \"kdm_p50\";  label = \"50%\";  width = 9; }"
    "      : button { key = \"kdm_p75\";  label = \"75%\";  width = 9; }"
    "      : button { key = \"kdm_p100\"; label = \"100%\"; width = 9; }"
    "      : button { key = \"kdm_p125\"; label = \"125%\"; width = 9; }"
    "      : button { key = \"kdm_p150\"; label = \"150%\"; width = 9; }"
    "      : button { key = \"kdm_p200\"; label = \"200%\"; width = 9; }"
    "    }"
    "    : text { label = \"Overall scales text + arrows + offsets together.\"; }"
    "    : text { label = \"Text / Arrow are EXTRA factors on top of Overall.\"; }"
    "  }"
    "  : row {"
    "    : popup_list { key = \"kdm_prec\"; width = 40;"
    "      label = \"Decimals:\"; }"
    "    : toggle { key = \"kdm_keep\"; value = \"1\";"
    "      label = \"Keep dimensions selected after\"; }"
    "  }"
    "  : text { key = \"kdm_error\"; label = \"\"; width = 82; }"
    "  : row { alignment = centered;"
    "    : button { key = \"accept\"; label = \"  Execute  \";"
    "      width = 18; is_default = true; }"
    "    : button { key = \"cancel\"; label = \"  Cancel  \";"
    "      width = 18; is_cancel = true; }"
    "  }"
    "}"))

(defun kdm:write-dcl (/ fname fh line)
  (setq fname (vl-filename-mktemp "KhaledDimMaster" nil ".dcl")
        fh    (open fname "w"))
  (if fh
    (progn
      (foreach line (kdm:dcl-lines) (write-line line fh))
      (close fh)
      fname)
    nil))

(defun kdm:fill-popup (key items / item)
  (start_list key)
  (foreach item items (add_list item))
  (end_list))

(defun kdm:dialog-mode (/ apply-mode key)
  ;; Grey out the change controls unless "Apply" is chosen.
  (setq apply-mode (= (get_tile "kdm_act_apply") "1"))
  (foreach key '("kdm_style" "kdm_newstyle" "kdm_clearovr"
                 "kdm_layer" "kdm_newlayer" "kdm_color"
                 "kdm_overall" "kdm_textf" "kdm_arrowf" "kdm_prec"
                 "kdm_p50" "kdm_p75" "kdm_p100"
                 "kdm_p125" "kdm_p150" "kdm_p200" "kdm_keep")
    (mode_tile key (if apply-mode 0 1))))

(defun kdm:dialog-error (msg)
  (set_tile "kdm_error" (strcat ">> " msg))
  nil)

(defun kdm:accept-dialog (/ action style-idx layer-idx color-idx prec-idx
                            style layer newstyle newlayer
                            fo ft fa prec)
  ;; Reads + validates everything. On any error the dialog stays open
  ;; and NOTHING in the drawing has been touched yet.
  (setq action (cond ((= (get_tile "kdm_act_delete") "1") "delete")
                     ((= (get_tile "kdm_act_select") "1") "select")
                     (T "apply")))
  (if (/= action "apply")
    (progn
      (setq *kdm-opts*
        (list (cons 'action action) (cons 'keep T)))
      (done_dialog 1))
    (progn
      (setq style-idx (atoi (get_tile "kdm_style"))
            layer-idx (atoi (get_tile "kdm_layer"))
            color-idx (atoi (get_tile "kdm_color"))
            prec-idx  (atoi (get_tile "kdm_prec"))
            style     (if (> style-idx 0)
                        (nth (1- style-idx) *kdm-styles*))
            layer     (if (> layer-idx 0)
                        (nth (1- layer-idx) *kdm-layers*))
            newstyle  (kdm:trim (get_tile "kdm_newstyle"))
            newlayer  (kdm:trim (get_tile "kdm_newlayer"))
            fo (kdm:parse-factor (get_tile "kdm_overall"))
            ft (kdm:parse-factor (get_tile "kdm_textf"))
            fa (kdm:parse-factor (get_tile "kdm_arrowf"))
            prec (if (> prec-idx 0) (1- prec-idx)))
      (cond
        ((not fo)
         (kdm:dialog-error
           "Overall factor must be a number from 0.10 to 10.00 (example 1.50)."))
        ((not ft)
         (kdm:dialog-error
           "Text extra factor must be a number from 0.10 to 10.00."))
        ((not fa)
         (kdm:dialog-error
           "Arrow extra factor must be a number from 0.10 to 10.00."))
        ((and (/= newstyle "") (not (kdm:valid-name-p newstyle)))
         (kdm:dialog-error
           "New style name contains a forbidden character: < > / \\ \" : ; ? * | , = `"))
        ((and (/= newlayer "") (not (kdm:valid-name-p newlayer)))
         (kdm:dialog-error
           "New layer name contains a forbidden character: < > / \\ \" : ; ? * | , = `"))
        ((and (/= newlayer "") layer)
         (kdm:dialog-error
           "Layer: choose an existing layer OR type a new layer name, not both."))
        ((and (not style) (= newstyle "") (not layer) (= newlayer "")
              (= fo 1.0) (= ft 1.0) (= fa 1.0) (not prec))
         (kdm:dialog-error
           "Nothing to change: pick a style/layer, type a new name, or set a size factor."))
        (T
         (setq *kdm-opts*
           (list (cons 'action "apply")
                 (cons 'style style)
                 (cons 'newstyle (if (= newstyle "") nil newstyle))
                 (cons 'clearovr (= (get_tile "kdm_clearovr") "1"))
                 (cons 'layer layer)
                 (cons 'newlayer (if (= newlayer "") nil newlayer))
                 (cons 'color (nth color-idx '(7 1 2 3 4 5 6 7 8)))
                 (cons 'overall fo)
                 (cons 'textf ft)
                 (cons 'arrowf fa)
                 (cons 'prec prec)
                 (cons 'keep (= (get_tile "kdm_keep") "1"))))
         (done_dialog 1))))))

(defun kdm:show-dialog (summary1 summary2 / dclfile dcl-id result)
  (setq *kdm-styles* (kdm:table-names "DIMSTYLE" T)
        *kdm-layers*
          (vl-remove-if
            '(lambda (x) (= (strcase x) "DEFPOINTS"))
            (kdm:table-names "LAYER" nil))
        dclfile (kdm:write-dcl))
  (cond
    ((not dclfile)
     (alert "Khaled DimMaster: could not create the dialog file.")
     nil)
    (T
     (setq dcl-id (load_dialog dclfile))
     (if (or (< dcl-id 0) (not (new_dialog "kdm_main" dcl-id)))
       (progn
         (if (>= dcl-id 0) (unload_dialog dcl-id))
         (vl-file-delete dclfile)
         (alert "Khaled DimMaster: dialog failed to load.")
         nil)
       (progn
         (set_tile "kdm_summary1" summary1)
         (set_tile "kdm_summary2" summary2)
         (kdm:fill-popup "kdm_style"
           (cons "<Keep current style>" *kdm-styles*))
         (kdm:fill-popup "kdm_layer"
           (cons "<Keep current layer>" *kdm-layers*))
         (kdm:fill-popup "kdm_color"
           '("Default (7)" "Red (1)" "Yellow (2)" "Green (3)"
             "Cyan (4)" "Blue (5)" "Magenta (6)" "White (7)" "Grey (8)"))
         (kdm:fill-popup "kdm_prec"
           '("<Keep precision>" "0 decimals" "1 decimal" "2 decimals"
             "3 decimals" "4 decimals"))
         (set_tile "kdm_style" "0")
         (set_tile "kdm_layer" "0")
         (set_tile "kdm_color" "0")
         (set_tile "kdm_prec" "0")
         (set_tile "kdm_overall" "1.00")
         (set_tile "kdm_textf" "1.00")
         (set_tile "kdm_arrowf" "1.00")
         (action_tile "kdm_act_apply"  "(kdm:dialog-mode)")
         (action_tile "kdm_act_delete" "(kdm:dialog-mode)")
         (action_tile "kdm_act_select" "(kdm:dialog-mode)")
         (action_tile "kdm_p50"  "(set_tile \"kdm_overall\" \"0.50\")")
         (action_tile "kdm_p75"  "(set_tile \"kdm_overall\" \"0.75\")")
         (action_tile "kdm_p100" "(set_tile \"kdm_overall\" \"1.00\")")
         (action_tile "kdm_p125" "(set_tile \"kdm_overall\" \"1.25\")")
         (action_tile "kdm_p150" "(set_tile \"kdm_overall\" \"1.50\")")
         (action_tile "kdm_p200" "(set_tile \"kdm_overall\" \"2.00\")")
         (action_tile "accept" "(kdm:accept-dialog)")
         (action_tile "cancel" "(done_dialog 0)")
         (kdm:dialog-mode)
         (setq result (start_dialog))
         (unload_dialog dcl-id)
         (vl-file-delete dclfile)
         result)))))

;;; ------------------------- execution -------------------------

(defun kdm:opt (key opts) (cdr (assoc key opts)))

(defun kdm:apply-one (ename opts target-style baked-p target-layer
                      / obj fo ft fa prec vals anno arrow-zero base)
  ;; Applies the options to ONE dimension. Returns (anno arrow-zero).
  (setq obj (vlax-ename->vla-object ename)
        fo (kdm:opt 'overall opts)
        ft (kdm:opt 'textf opts)
        fa (kdm:opt 'arrowf opts)
        prec (kdm:opt 'prec opts)
        anno nil arrow-zero nil)
  (if target-style
    (vla-put-StyleName obj target-style))
  (if (and target-style (kdm:opt 'clearovr opts))
    (kdm:clear-overrides ename))
  (if (not baked-p)
    (progn
      ;; Existing style (or kept style): size factors become
      ;; per-dimension overrides, so nothing else in the drawing moves.
      (setq vals (if target-style (kdm:style-values target-style)))
      (if (/= fo 1.0)
        (progn
          (setq base (if vals (car vals) (vla-get-ScaleFactor obj)))
          (if (> base 0.0)
            (vla-put-ScaleFactor obj (* base fo))
            (setq anno T))))       ; annotative: governed by anno scale
      (if (/= ft 1.0)
        (progn
          (setq base (if vals (cadr vals) (vla-get-TextHeight obj)))
          (vla-put-TextHeight obj (* base ft))))
      (if (/= fa 1.0)
        (progn
          (setq base (if vals (caddr vals) (vla-get-ArrowheadSize obj)))
          (if (> base 0.0)
            (vla-put-ArrowheadSize obj (* base fa))
            (setq arrow-zero T))))))
  ;; Precision: baked into a newly created style; otherwise an override.
  ;; (Also applied as override if overrides were kept, to honour choice.)
  (if (and prec (or (not baked-p) (not (kdm:opt 'clearovr opts))))
    (vla-put-PrimaryUnitsPrecision obj prec))
  (if target-layer
    (vla-put-Layer obj target-layer))
  (vlax-release-object obj)
  (list anno arrow-zero))

(defun kdm:reselect (/ e)
  ;; Re-grip the dimensions that still exist.
  (setq *kdm-ss* (ssadd))
  (foreach e *kdm-dims*
    (if (entget e) (ssadd e *kdm-ss*)))
  (sssetfirst nil *kdm-ss*))

(defun kdm:execute-delete (stats / e ed deleted skipped failed)
  (setq deleted 0 skipped 0 failed 0)
  (if (not (kdm:confirm
             (strcat "DELETE "
                     (itoa (- (kdm:opt 'dims stats)
                              (kdm:opt 'locked stats)))
                     " dimensions? Locked-layer dimensions ("
                     (itoa (kdm:opt 'locked stats))
                     ") will be skipped. UNDO can reverse this.")))
    "Delete cancelled. Nothing changed."
    (progn
      (foreach e *kdm-dims*
        (setq ed (entget e))
        (cond
          ((kdm:layer-locked-p (kdm:dxf 8 ed))
           (setq skipped (1+ skipped)))
          ((entdel e) (setq deleted (1+ deleted)))
          (T (setq failed (1+ failed)))))
      (sssetfirst nil nil)
      (strcat "Khaled DimMaster: " (itoa deleted) " dimensions DELETED, "
              (itoa skipped) " skipped (locked layer), "
              (itoa failed) " failed. Nothing saved; UNDO reverses this."))))

(defun kdm:execute-apply (opts stats / target-style baked-p base-style
                          style-note target-layer layer-note
                          e ed result processed skipped failed
                          anno-count arrow-count first-error report)
  (setq processed 0 skipped 0 failed 0
        anno-count 0 arrow-count 0 first-error nil
        style-note "" layer-note "" baked-p nil)
  ;; ---- resolve / create the target style first (before any edit) ----
  (cond
    ((kdm:opt 'newstyle opts)
     (setq target-style (kdm:opt 'newstyle opts))
     (if (tblsearch "DIMSTYLE" target-style)
       (setq style-note
         (strcat " Style '" target-style
                 "' already existed: applied as-is (not overwritten),"
                 " size factors written as overrides."))
       (progn
         (setq base-style
           (cond ((kdm:opt 'style opts))
                 ((kdm:dxf 3 (entget (car *kdm-dims*))))
                 ((getvar "DIMSTYLE"))))
         (if (and base-style (tblsearch "DIMSTYLE" base-style)
                  (kdm:create-style target-style base-style
                    (kdm:opt 'overall opts) (kdm:opt 'textf opts)
                    (kdm:opt 'arrowf opts) (kdm:opt 'prec opts)))
           (setq baked-p T
                 style-note
                   (strcat " New style '" target-style
                           "' created as a copy of '" base-style
                           "' with the size factors baked in."
                           (if (<= (car (kdm:style-values base-style)) 0.0)
                             (strcat " NOTE: base style was annotative"
                                     " (DIMSCALE 0); the new style is"
                                     " non-annotative with DIMSCALE = "
                                     (rtos (kdm:opt 'overall opts) 2 2) ".")
                             "")))
           (setq target-style nil
                 style-note
                   " ERROR: new style could not be created; no dimension was changed.")))))
    ((kdm:opt 'style opts)
     (setq target-style (kdm:opt 'style opts))))
  (if (and (kdm:opt 'newstyle opts) (not target-style))
    (strcat "Khaled DimMaster:" style-note)
    (progn
      ;; ---- resolve / create the target layer ----
      (cond
        ((kdm:opt 'newlayer opts)
         (setq target-layer (kdm:opt 'newlayer opts))
         (if (tblsearch "LAYER" target-layer)
           (setq layer-note
             (strcat " Layer '" target-layer
                     "' already existed: used as-is (colour untouched)."))
           (if (kdm:create-layer target-layer (kdm:opt 'color opts))
             (setq layer-note
               (strcat " New layer '" target-layer "' created."))
             (setq target-layer nil
                   layer-note
                     " ERROR: new layer could not be created; dimensions were not moved."))))
        ((kdm:opt 'layer opts)
         (setq target-layer (kdm:opt 'layer opts))))
      ;; ---- process every dimension, isolated failures ----
      (foreach e *kdm-dims*
        (setq ed (entget e))
        (if (kdm:layer-locked-p (kdm:dxf 8 ed))
          (setq skipped (1+ skipped))
          (progn
            (setq result
              (vl-catch-all-apply 'kdm:apply-one
                (list e opts target-style baked-p target-layer)))
            (if (vl-catch-all-error-p result)
              (progn
                (setq failed (1+ failed))
                (if (not first-error)
                  (setq first-error (vl-catch-all-error-message result))))
              (progn
                (setq processed (1+ processed))
                (if (car result) (setq anno-count (1+ anno-count)))
                (if (cadr result) (setq arrow-count (1+ arrow-count))))))))
      (if (kdm:opt 'keep opts)
        (kdm:reselect)
        (sssetfirst nil nil))
      (setq report
        (strcat "Khaled DimMaster: " (itoa processed)
                " dimensions processed, " (itoa skipped)
                " skipped (locked layer), " (itoa failed) " failed."
                style-note layer-note
                (if (> anno-count 0)
                  (strcat " " (itoa anno-count)
                          " annotative dimension(s) skipped for overall"
                          " scaling (annotation scale governs them).")
                  "")
                (if (> arrow-count 0)
                  (strcat " " (itoa arrow-count)
                          " dimension(s) have arrow size 0 (tick/none),"
                          " arrow factor not applied there.")
                  "")
                (if (> (kdm:opt 'manual stats) 0)
                  (strcat " " (itoa (kdm:opt 'manual stats))
                          " dimension(s) carry manual text overrides;"
                          " their text was NOT changed.")
                  "")
                (if first-error
                  (strcat " First error: " first-error) "")
                " Nothing saved; UNDO reverses this whole operation."))
      (if (> failed 0) (alert report))
      report)))

(defun kdm:execute (opts stats / action)
  (setq action (kdm:opt 'action opts))
  (cond
    ((= action "delete") (kdm:execute-delete stats))
    ((= action "select")
     (kdm:reselect)
     (strcat "Khaled DimMaster: " (itoa (kdm:opt 'dims stats))
             " dimensions selected (grips shown). Nothing changed."))
    (T (kdm:execute-apply opts stats))))

;;; ------------------------- main command -------------------------

(defun kdm:begin ()
  (setq *kdm-old-echo* (getvar "CMDECHO")
        *kdm-dims* nil *kdm-ss* nil *kdm-opts* nil)
  (setvar "CMDECHO" 0)
  (vl-catch-all-apply 'vla-StartUndoMark (list (kdm:doc))))

(defun kdm:finish (msg)
  (if msg (princ (strcat "\n" msg)))
  (vl-catch-all-apply 'vla-EndUndoMark (list (kdm:doc)))
  (if *kdm-old-echo* (setvar "CMDECHO" *kdm-old-echo*))
  (princ))

(defun kdm:error (msg)
  (kdm:highlight nil)
  (vl-catch-all-apply 'vla-EndUndoMark (list (kdm:doc)))
  (if *kdm-old-echo* (setvar "CMDECHO" *kdm-old-echo*))
  (if (and msg
           (/= msg "Function cancelled")
           (/= msg "quit / exit abort"))
    (princ (strcat "\nKhaled DimMaster error: " msg
                   " | Nothing saved. Use UNDO if needed.")))
  (princ))

(defun kdm:get-selection (/ ss)
  ;; Honour a pickfirst (pre-)selection if one exists.
  (setq ss (ssget "_I"))
  (if (and ss (> (sslength ss) 0))
    (progn
      (princ "\nUsing your current pre-selection.")
      ss)
    (progn
      (princ
        (strcat "\nSelect the plan area (window / crossing / pick)."
                " ONLY dimensions inside it will be taken."
                " Type ALL for the whole current space."))
      (ssget))))

(defun kdm:run (/ *error* ss stats result summary1 summary2)
  (setq *error* 'kdm:error)
  (kdm:begin)
  (setq ss (kdm:get-selection))
  (cond
    ((not ss)
     (kdm:finish "Khaled DimMaster: cancelled. Nothing changed."))
    (T
     (setq stats (kdm:collect ss))
     (if (= (kdm:opt 'dims stats) 0)
       (kdm:finish
         (strcat "Khaled DimMaster: no dimensions found in the selection ("
                 (itoa (kdm:opt 'total stats))
                 " objects selected). Nothing changed."))
       (progn
         (setq summary1
                 (strcat "Selected objects: " (itoa (kdm:opt 'total stats))
                         "  |  Dimensions found: "
                         (itoa (kdm:opt 'dims stats))
                         "  |  Other objects ignored: "
                         (itoa (kdm:opt 'other stats)))
               summary2
                 (strcat (kdm:types-string (kdm:opt 'types stats))
                         "  |  Locked: " (itoa (kdm:opt 'locked stats))
                         "  |  Manual text: "
                         (itoa (kdm:opt 'manual stats))))
         (princ (strcat "\n" summary1 "\n" summary2))
         (kdm:highlight T)
         (setq result (kdm:show-dialog summary1 summary2))
         (kdm:highlight nil)
         (if (= result 1)
           (kdm:finish (kdm:execute *kdm-opts* stats))
           (kdm:finish "Khaled DimMaster: cancelled. Nothing changed."))))))
  (princ))

(defun c:KDIM () (kdm:run) (princ))
(defun c:DIMMASTER () (kdm:run) (princ))

(defun c:KDIMHELP ()
  (princ
    (strcat
      "\nKhaled DimMaster v" *kdm-version*
      "\n  KDIM / DIMMASTER : select any part of the plan; only its"
      "\n    dimensions are taken, then a dialog lets you apply or"
      "\n    create a dimension style, move/create a layer, enlarge"
      "\n    or shrink for printing, set decimals, delete (confirmed),"
      "\n    or only select them. One UNDO reverses everything."
      "\n  Size example: Overall 1.50 = 150% (text+arrows+offsets)."
      "\n  Text/Arrow factors are extra, on top of Overall."))
  (princ))

(princ
  (strcat "\nKhaled DimMaster v" *kdm-version*
          " loaded. Type KDIM to control dimensions, KDIMHELP for help."))
(princ)

;;; End of Khaled-DimMaster.lsp
