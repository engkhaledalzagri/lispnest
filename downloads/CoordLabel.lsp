;;; =====================================================================
;;; CoordLabel.lsp - Label point coordinates with a leader line
;;; LispNest free AutoLISP utility, compatible with AutoCAD software
;;; (AutoCAD 2018 or later, Windows). Not affiliated with Autodesk.
;;; Version : 1.0.0
;;; Command : XYLAB
;;; Usage   : Type XYLAB, click the point to label, then click where
;;;           the label goes. A simple leader LINE is drawn from the
;;;           point to the label, with TEXT "X=123.456 Y=78.900"
;;;           (3 decimals, current UCS). Repeat for more points;
;;;           press Enter or Esc to finish.
;;; License : Free to use and share. No warranty; check results before
;;;           using them for setting out or construction.
;;; =====================================================================
(vl-load-com)

(defun c:XYLAB (/ *error* oldecho undo-open height pt labelpt labeled skipped done)
  (setq oldecho (getvar "CMDECHO"))
  (defun *error* (msg)
    (setvar "CMDECHO" oldecho)
    (if undo-open (command "_.UNDO" "_End"))
    (if (and msg (not (member msg '("Function cancelled" "quit / exit abort"))))
      (princ (strcat "\nXYLAB error: " msg))
      (princ "\nXYLAB cancelled."))
    (princ))
  (setvar "CMDECHO" 0)
  (command "_.UNDO" "_Begin")
  (setq undo-open T)
  (setq height (getvar "TEXTSIZE"))
  (if (or (not (numberp height)) (<= height 0.0)) (setq height 0.25))
  (setq labeled 0 skipped 0 done nil)
  (while (not done)
    (setq pt (getpoint "\nPick point to label <Enter to finish>: "))
    (if (not pt)
      (setq done T)
      (progn
        (setq labelpt (getpoint pt "\nPick label position: "))
        (if (not labelpt)
          (progn
            (setq skipped (1+ skipped))
            (princ "\nXYLAB: no label position, point skipped."))
          (progn
            (entmake (list '(0 . "LINE")
                           (cons 10 pt)
                           (cons 11 labelpt)))
            (entmake
              (list '(0 . "TEXT")
                    (cons 10 (list (+ (car labelpt) (* 0.3 height))
                                   (cadr labelpt)
                                   (cond ((caddr labelpt)) (0.0))))
                    (cons 40 height)
                    (cons 1 (strcat "X=" (rtos (car pt) 2 3)
                                    " Y=" (rtos (cadr pt) 2 3)))
                    (cons 7 (getvar "TEXTSTYLE"))
                    (cons 50 0.0)
                    '(72 . 0)       ; horizontal: left
                    '(73 . 2)       ; vertical: middle
                    (cons 11 (list (+ (car labelpt) (* 0.3 height))
                                   (cadr labelpt)
                                   (cond ((caddr labelpt)) (0.0))))))
            (setq labeled (1+ labeled)))))))
  (command "_.UNDO" "_End")
  (setq undo-open nil)
  (setvar "CMDECHO" oldecho)
  (princ (strcat "\nXYLAB done: " (itoa labeled) " labeled, "
                 (itoa skipped) " skipped."))
  (princ))

(princ "\nCoordLabel 1.0.0 loaded. Type XYLAB to label coordinates.")
(princ)
