;;; =====================================================================
;;; NumInc.lsp - Place incrementing number labels
;;; CAD Lisp free AutoLISP utility, compatible with AutoCAD software
;;; (AutoCAD 2018 or later, Windows). Not affiliated with Autodesk.
;;; Version : 1.0.0
;;; Command : NUMINC
;;; Usage   : Type NUMINC, enter the start number, an optional
;;;           prefix and suffix (for example prefix "D-" gives
;;;           D-1, D-2, D-3), and the step. Then click each label
;;;           position; the number advances by the step after every
;;;           click. Press Enter or Esc to finish.
;;; Notes   : Step may be negative for counting down, but not zero.
;;;           Label height follows your current TEXTSIZE. The whole
;;;           run is one UNDO step; the drawing is not saved.
;;; License : Free to use and share. No warranty; check results before
;;;           issuing drawings.
;;; =====================================================================
(vl-load-com)

;; Format one label: prefix + number + suffix.
(defun numinc:label (prefix number suffix)
  (strcat prefix (itoa number) suffix))

(defun c:NUMINC (/ *error* oldecho undo-open height start prefix suffix
                   step number pt placed done)
  (setq oldecho (getvar "CMDECHO"))
  (defun *error* (msg)
    (setvar "CMDECHO" oldecho)
    (if undo-open (command "_.UNDO" "_End"))
    (if (and msg (not (member msg '("Function cancelled" "quit / exit abort"))))
      (princ (strcat "\nNUMINC error: " msg))
      (princ "\nNUMINC cancelled."))
    (princ))
  (setq start (getint "\nNUMINC - start number <1>: "))
  (if (not start) (setq start 1))
  (setq prefix (getstring T "\nNUMINC - prefix text (Enter = none): "))
  (if (not prefix) (setq prefix ""))
  (setq suffix (getstring T "\nNUMINC - suffix text (Enter = none): "))
  (if (not suffix) (setq suffix ""))
  (setq step nil)
  (while (not step)
    (setq step (getint "\nNUMINC - step (non-zero, negative counts down) <1>: "))
    (cond
      ((not step) (setq step 1))
      ((zerop step)
       (princ "\nNUMINC: step cannot be zero, try again.")
       (setq step nil))))
  (setq height (getvar "TEXTSIZE"))
  (if (or (not (numberp height)) (<= height 0.0)) (setq height 0.25))
  (setvar "CMDECHO" 0)
  (command "_.UNDO" "_Begin")
  (setq undo-open T)
  (setq number start placed 0 done nil)
  (princ (strcat "\nNUMINC: click label positions, next is \""
                 (numinc:label prefix number suffix)
                 "\". Enter/Esc to finish."))
  (while (not done)
    (setq pt (getpoint
               (strcat "\nPlace \"" (numinc:label prefix number suffix)
                       "\" <Enter to finish>: ")))
    (if (not pt)
      (setq done T)
      (progn
        (entmake
          (list '(0 . "TEXT")
                (cons 10 pt)
                (cons 11 pt)
                (cons 40 height)
                (cons 1 (numinc:label prefix number suffix))
                (cons 7 (getvar "TEXTSTYLE"))
                (cons 50 0.0)
                '(72 . 1)           ; horizontal: centre
                '(73 . 2)))         ; vertical: middle
        (setq placed (1+ placed)
              number (+ number step)))))
  (command "_.UNDO" "_End")
  (setq undo-open nil)
  (setvar "CMDECHO" oldecho)
  (princ (strcat "\nNUMINC done: " (itoa placed) " label(s) placed"
                 (if (> placed 0)
                   (strcat ", next number would be "
                           (numinc:label prefix number suffix) ".")
                   ".")))
  (princ))

(princ "\nNumInc 1.0.0 loaded. Type NUMINC to place incrementing labels.")
(princ)
