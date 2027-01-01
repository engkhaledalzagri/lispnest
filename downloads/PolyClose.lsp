;;; =====================================================================
;;; PolyClose.lsp - Close open lightweight polylines in bulk
;;; CAD Lisp free AutoLISP utility, compatible with AutoCAD software
;;; (AutoCAD 2018 or later, Windows). Not affiliated with Autodesk.
;;; Version : 1.0.0
;;; Command : PCLOSE
;;; Usage   : Type PCLOSE, then choose scope: All polylines in the
;;;           current space, or Select them yourself. Every open
;;;           LWPOLYLINE is closed (group 70 closed flag set);
;;;           already-closed ones are left alone. Old-style POLYLINE
;;;           objects are NOT touched and are reported as skipped,
;;;           as are polylines on locked layers.
;;; Notes   : The whole run is one UNDO step; the drawing is not saved.
;;; License : Free to use and share. No warranty; check results before
;;;           using closed polylines for areas or quantities.
;;; =====================================================================
(vl-load-com)

(defun pclose:layer-locked-p (layer / rec)
  (setq rec (tblsearch "LAYER" layer))
  (and rec (not (zerop (logand 4 (cond ((cdr (assoc 70 rec))) (0)))))))

(defun c:PCLOSE (/ *error* oldecho undo-open scope ss i ename elist typ layer
                   flags closed already skipped-old skipped-locked)
  (setq oldecho (getvar "CMDECHO"))
  (defun *error* (msg)
    (setvar "CMDECHO" oldecho)
    (if undo-open (command "_.UNDO" "_End"))
    (if (and msg (not (member msg '("Function cancelled" "quit / exit abort"))))
      (princ (strcat "\nPCLOSE error: " msg))
      (princ "\nPCLOSE cancelled."))
    (princ))
  (initget "All Select")
  (setq scope (getkword "\nPCLOSE - scope [All in current space/Select] <Select>: "))
  (setq ss
    (if (= scope "All")
      (ssget "_X" (list '(0 . "LWPOLYLINE,POLYLINE")
                        (cons 410 (getvar "CTAB"))))
      (progn
        (princ "\nPCLOSE: select polylines.")
        (ssget '((0 . "LWPOLYLINE,POLYLINE"))))))
  (if (not ss)
    (princ "\nPCLOSE: no polylines selected.")
    (progn
      (setvar "CMDECHO" 0)
      (command "_.UNDO" "_Begin")
      (setq undo-open T)
      (setq i 0 closed 0 already 0 skipped-old 0 skipped-locked 0)
      (repeat (sslength ss)
        (setq ename (ssname ss i)
              i     (1+ i)
              elist (entget ename)
              typ   (cdr (assoc 0 elist))
              layer (cond ((cdr (assoc 8 elist))) ("0")))
        (cond
          ((= typ "POLYLINE")
           (setq skipped-old (1+ skipped-old)))
          ((pclose:layer-locked-p layer)
           (setq skipped-locked (1+ skipped-locked)))
          (T
           (setq flags (cond ((cdr (assoc 70 elist))) (0)))
           (if (not (zerop (logand 1 flags)))
             (setq already (1+ already))
             (progn
               (entmod
                 (if (assoc 70 elist)
                   (subst (cons 70 (logior flags 1)) (assoc 70 elist) elist)
                   (append elist (list (cons 70 1)))))
               (entupd ename)
               (setq closed (1+ closed)))))))
      (command "_.UNDO" "_End")
      (setq undo-open nil)
      (setvar "CMDECHO" oldecho)
      (princ
        (strcat "\nPCLOSE done: " (itoa closed) " closed, "
                (itoa already) " already closed, "
                (itoa skipped-old) " old-style POLYLINE skipped, "
                (itoa skipped-locked) " on locked layers skipped."))))
  (princ))

(princ "\nPolyClose 1.0.0 loaded. Type PCLOSE to close open polylines.")
(princ)
