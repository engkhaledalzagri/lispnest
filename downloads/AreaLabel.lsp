;;; =====================================================================
;;; AreaLabel.lsp - Label the area of closed objects
;;; CAD Lisp free AutoLISP utility, compatible with AutoCAD software
;;; (AutoCAD 2018 or later, Windows). Not affiliated with Autodesk.
;;; Version : 1.0.0
;;; Command : ALAB
;;; Usage   : Type ALAB, pick a closed LWPOLYLINE, POLYLINE, CIRCLE,
;;;           ELLIPSE or HATCH, then pick where the label goes. A TEXT
;;;           label "A = 12.50 m2" is placed there. Type P (Perimeter)
;;;           at the pick prompt to toggle adding a second line with
;;;           the perimeter "P = 14.00 m" (not available for HATCH).
;;;           Repeat for more objects; press Enter or Esc to finish.
;;; Note    : Areas assume drawing units are METRES, so the label is
;;;           in square metres (m2). Check your units before using
;;;           the values for quantities.
;;; License : Free to use and share. No warranty; check results before
;;;           using them for quantities or construction.
;;; =====================================================================
(vl-load-com)

;; Return (area perimeter-or-nil) for a valid closed object, else nil.
;; Sets alab:reason to a short explanation when returning nil.
(defun alab:measure (ename / elist typ area perim obj)
  (setq elist (entget ename)
        typ   (cdr (assoc 0 elist))
        alab:reason nil)
  (cond
    ((not (member typ '("LWPOLYLINE" "POLYLINE" "CIRCLE" "ELLIPSE" "HATCH")))
     (setq alab:reason (strcat typ " is not a closed area object"))
     nil)
    ((and (member typ '("LWPOLYLINE" "POLYLINE"))
          (zerop (logand 1 (cond ((cdr (assoc 70 elist))) (0)))))
     (setq alab:reason "polyline is not closed")
     nil)
    ((= typ "HATCH")
     (setq obj  (vlax-ename->vla-object ename)
           area (vl-catch-all-apply 'vla-get-Area (list obj)))
     (if (or (vl-catch-all-error-p area) (not (numberp area)) (<= area 0.0))
       (progn (setq alab:reason "hatch has no measurable area") nil)
       (list area nil)))            ; hatch perimeter is not exposed
    (T
     (setq area (vl-catch-all-apply 'vlax-curve-getArea (list ename)))
     (if (or (vl-catch-all-error-p area) (not (numberp area)) (<= area 0.0))
       (progn (setq alab:reason "object has zero or invalid area") nil)
       (progn
         (setq perim
           (vl-catch-all-apply
             '(lambda (e)
                (vlax-curve-getDistAtParam e (vlax-curve-getEndParam e)))
             (list ename)))
         (list area (if (and (numberp perim) (> perim 0.0)) perim nil)))))))

;; Create one middle-centred TEXT at pt. Returns T on success.
(defun alab:text (pt height str)
  (entmake
    (list '(0 . "TEXT")
          (cons 10 pt)
          (cons 11 pt)
          (cons 40 height)
          (cons 1 str)
          (cons 7 (getvar "TEXTSTYLE"))
          (cons 50 0.0)
          '(72 . 1)                 ; horizontal: centre
          '(73 . 2))))              ; vertical: middle

(defun c:ALAB (/ *error* oldecho undo-open height pick ename meas pt
                 include-perim labeled skipped done)
  (setq oldecho (getvar "CMDECHO"))
  (defun *error* (msg)
    (setvar "CMDECHO" oldecho)
    (if undo-open (command "_.UNDO" "_End"))
    (if (and msg (not (member msg '("Function cancelled" "quit / exit abort"))))
      (princ (strcat "\nALAB error: " msg))
      (princ "\nALAB cancelled."))
    (princ))
  (setvar "CMDECHO" 0)
  (command "_.UNDO" "_Begin")
  (setq undo-open T)
  (setq height (getvar "TEXTSIZE"))
  (if (or (not (numberp height)) (<= height 0.0)) (setq height 0.25))
  (setq include-perim nil labeled 0 skipped 0 done nil)
  (princ "\nALAB: areas assume drawing units are metres (label in m2).")
  (while (not done)
    (initget "Perimeter")
    (setq pick
      (entsel
        (strcat "\nPick closed polyline/circle/ellipse/hatch, "
                "[Perimeter "
                (if include-perim "ON" "OFF")
                "] <Enter to finish>: ")))
    (cond
      ((= pick "Perimeter")
       (setq include-perim (not include-perim))
       (princ (strcat "\nALAB: perimeter line "
                      (if include-perim "ON." "OFF."))))
      ((not pick)
       (setq done T))
      (T
       (setq ename (car pick)
             meas  (alab:measure ename))
       (if (not meas)
         (progn
           (setq skipped (1+ skipped))
           (princ (strcat "\nALAB: skipped - " alab:reason ".")))
         (progn
           (setq pt (getpoint "\nPick label position: "))
           (if (not pt)
             (progn
               (setq skipped (1+ skipped))
               (princ "\nALAB: no label position, object skipped."))
             (progn
               (alab:text pt height
                          (strcat "A = " (rtos (car meas) 2 2) " m2"))
               (if include-perim
                 (if (cadr meas)
                   (alab:text (list (car pt) (- (cadr pt) (* 1.6 height))
                                    (cond ((caddr pt)) (0.0)))
                              height
                              (strcat "P = " (rtos (cadr meas) 2 2) " m"))
                   (princ "\nALAB: perimeter not available for this object.")))
               (setq labeled (1+ labeled)))))))))
  (command "_.UNDO" "_End")
  (setq undo-open nil)
  (setvar "CMDECHO" oldecho)
  (princ (strcat "\nALAB done: " (itoa labeled) " labeled, "
                 (itoa skipped) " skipped."))
  (princ))

(princ "\nAreaLabel 1.0.0 loaded. Type ALAB to label areas.")
(princ)
