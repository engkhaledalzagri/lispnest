;;; =====================================================================
;;; DimAudit.lsp - Find dimensions with manual text overrides
;;; CAD Lisp free AutoLISP utility, compatible with AutoCAD software
;;; (AutoCAD 2018 or later, Windows). Not affiliated with Autodesk.
;;; Version : 1.0.0
;;; Command : DIMAUDIT
;;; Usage   : Type DIMAUDIT, choose Report, Highlight or
;;;           Unhighlight, then scope: All dimensions in the
;;;           current space, or Select them yourself. Report lists
;;;           every dimension whose text was typed manually instead
;;;           of showing the measured value, with its override text
;;;           and true measured value. Highlight marks those
;;;           dimensions on screen; Unhighlight clears the marks
;;;           (a REGEN also clears them).
;;; Notes   : Read-only: dimension text and values are never
;;;           modified. Dimensions on locked layers are still
;;;           audited and reported. An override that only adds a
;;;           prefix/suffix around the measured value is also
;;;           reported, so you can judge it yourself.
;;; License : Free to use and share. No warranty; check results before
;;;           issuing drawings.
;;; =====================================================================
(vl-load-com)

;; True when the dimension text (group 1) is a manual override:
;; present, non-empty and not the measured-value placeholder "<>".
(defun dimaudit:manual-p (elist / txt)
  (setq txt (cdr (assoc 1 elist)))
  (and txt (/= txt "") (/= txt "<>")))

(defun c:DIMAUDIT (/ *error* oldecho mode scope ss i ename elist
                     total manual measured)
  (setq oldecho (getvar "CMDECHO"))
  (defun *error* (msg)
    (setvar "CMDECHO" oldecho)
    (if (and msg (not (member msg '("Function cancelled" "quit / exit abort"))))
      (princ (strcat "\nDIMAUDIT error: " msg))
      (princ "\nDIMAUDIT cancelled."))
    (princ))
  (initget "Report Highlight Unhighlight")
  (setq mode (getkword "\nDIMAUDIT - mode [Report/Highlight/Unhighlight] <Report>: "))
  (if (not mode) (setq mode "Report"))
  (initget "All Select")
  (setq scope (getkword "\nDIMAUDIT - scope [All in current space/Select] <Select>: "))
  (setq ss
    (if (= scope "All")
      (ssget "_X" (list '(0 . "DIMENSION") (cons 410 (getvar "CTAB"))))
      (progn
        (princ "\nDIMAUDIT: select dimensions.")
        (ssget '((0 . "DIMENSION"))))))
  (if (not ss)
    (princ "\nDIMAUDIT: no dimensions selected.")
    (progn
      (setq i 0 total 0 manual 0)
      (if (= mode "Report")
        (princ "\nDIMAUDIT report - manual text overrides:"))
      (repeat (sslength ss)
        (setq ename (ssname ss i)
              i     (1+ i)
              elist (entget ename)
              total (1+ total))
        (cond
          ((= mode "Unhighlight")
           (redraw ename 4))
          ((dimaudit:manual-p elist)
           (setq manual   (1+ manual)
                 measured (cdr (assoc 42 elist)))
           (cond
             ((= mode "Highlight") (redraw ename 3))
             (T (princ
                  (strcat "\n  override \"" (cdr (assoc 1 elist))
                          "\"  measured = "
                          (if (numberp measured)
                            (rtos measured 2 3)
                            "n/a"))))))))
      (princ
        (strcat "\nDIMAUDIT done (" mode "): " (itoa total)
                " dimension(s) examined, " (itoa manual)
                " with manual text override"
                (cond
                  ((= mode "Highlight")
                   " highlighted on screen (Unhighlight or REGEN clears).")
                  ((= mode "Unhighlight") "; highlights cleared.")
                  ((zerop manual) ". All dimension text is measured. Good.")
                  (T ". Review each one before issuing."))))))
  (princ))

(princ "\nDimAudit 1.0.0 loaded. Type DIMAUDIT to audit dimension text.")
(princ)
