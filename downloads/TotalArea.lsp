;;; =====================================================================
;;; TotalArea.lsp - Sum the areas of closed objects
;;; CAD Lisp free AutoLISP utility, compatible with AutoCAD software
;;; (AutoCAD 2018 or later, Windows). Not affiliated with Autodesk.
;;; Version : 1.0.0
;;; Command : TAREA
;;; Usage   : Type TAREA, then choose scope: All closed objects in
;;;           the current space, or Select them yourself. The areas
;;;           of closed LWPOLYLINE, POLYLINE, CIRCLE, ELLIPSE and
;;;           HATCH objects are summed and reported, with the total
;;;           perimeter where it is available.
;;; Notes   : Read-only: nothing in the drawing changes. Areas assume
;;;           drawing units are METRES, so totals are in square
;;;           metres (m2) and metres (m). Open or invalid objects
;;;           are skipped and counted. Hatch perimeter is not
;;;           exposed by AutoCAD, so hatches add area only.
;;; License : Free to use and share. No warranty; check results before
;;;           using them for quantities or construction.
;;; =====================================================================
(vl-load-com)

;; Return (area perimeter-or-nil) for a valid closed object, else nil.
(defun tarea:measure (ename / elist typ area perim obj)
  (setq elist (entget ename)
        typ   (cdr (assoc 0 elist)))
  (cond
    ((not (member typ '("LWPOLYLINE" "POLYLINE" "CIRCLE" "ELLIPSE" "HATCH")))
     nil)
    ((and (member typ '("LWPOLYLINE" "POLYLINE"))
          (zerop (logand 1 (cond ((cdr (assoc 70 elist))) (0)))))
     nil)                                   ; polyline is not closed
    ((= typ "HATCH")
     (setq obj  (vlax-ename->vla-object ename)
           area (vl-catch-all-apply 'vla-get-Area (list obj)))
     (if (or (vl-catch-all-error-p area) (not (numberp area)) (<= area 0.0))
       nil
       (list area nil)))                    ; hatch perimeter not exposed
    (T
     (setq area (vl-catch-all-apply 'vlax-curve-getArea (list ename)))
     (if (or (vl-catch-all-error-p area) (not (numberp area)) (<= area 0.0))
       nil
       (progn
         (setq perim
           (vl-catch-all-apply
             '(lambda (e)
                (vlax-curve-getDistAtParam e (vlax-curve-getEndParam e)))
             (list ename)))
         (list area (if (and (numberp perim) (> perim 0.0)) perim nil)))))))

(defun c:TAREA (/ *error* oldecho scope ss i ename meas
                  measured skipped total-area total-perim perim-count)
  (setq oldecho (getvar "CMDECHO"))
  (defun *error* (msg)
    (setvar "CMDECHO" oldecho)
    (if (and msg (not (member msg '("Function cancelled" "quit / exit abort"))))
      (princ (strcat "\nTAREA error: " msg))
      (princ "\nTAREA cancelled."))
    (princ))
  (princ "\nTAREA: areas assume drawing units are metres (totals in m2).")
  (initget "All Select")
  (setq scope (getkword "\nTAREA - scope [All in current space/Select] <Select>: "))
  (setq ss
    (if (= scope "All")
      (ssget "_X" (list '(0 . "LWPOLYLINE,POLYLINE,CIRCLE,ELLIPSE,HATCH")
                        (cons 410 (getvar "CTAB"))))
      (progn
        (princ "\nTAREA: select closed objects.")
        (ssget '((0 . "LWPOLYLINE,POLYLINE,CIRCLE,ELLIPSE,HATCH"))))))
  (if (not ss)
    (princ "\nTAREA: no closed-object candidates selected.")
    (progn
      (setq i 0 measured 0 skipped 0
            total-area 0.0 total-perim 0.0 perim-count 0)
      (repeat (sslength ss)
        (setq ename (ssname ss i)
              i     (1+ i)
              meas  (tarea:measure ename))
        (if meas
          (progn
            (setq measured   (1+ measured)
                  total-area (+ total-area (car meas)))
            (if (cadr meas)
              (setq total-perim (+ total-perim (cadr meas))
                    perim-count (1+ perim-count))))
          (setq skipped (1+ skipped))))
      (princ
        (strcat "\nTAREA done: " (itoa measured) " object(s) measured, "
                (itoa skipped) " open/invalid skipped."
                "\nTotal area = " (rtos total-area 2 2) " m2"
                (if (> perim-count 0)
                  (strcat "\nTotal perimeter = " (rtos total-perim 2 2)
                          " m (from " (itoa perim-count) " object(s))")
                  "\nTotal perimeter = n/a (no measurable perimeters)")))))
  (princ))

(princ "\nTotalArea 1.0.0 loaded. Type TAREA to sum closed areas.")
(princ)
