;;; =====================================================================
;;; TotalLength.lsp - Sum the lengths of selected curves
;;; LispNest free AutoLISP utility | AutoCAD 2018+ (Windows)
;;; Version : 1.0.0
;;; Command : TLEN
;;; Usage   : Type TLEN, select lines / polylines / arcs / circles /
;;;           ellipses / splines. The total length (in drawing units),
;;;           the object count and a per-type breakdown are reported
;;;           on the command line. Nothing in the drawing is changed.
;;; License : Free to use and share. No warranty; check results before
;;;           using them for quantities or construction.
;;; =====================================================================
(vl-load-com)

(defun tlen:curve-length (ename / endparam)
  (setq endparam (vl-catch-all-apply 'vlax-curve-getEndParam (list ename)))
  (if (vl-catch-all-error-p endparam)
    nil
    (vl-catch-all-apply 'vlax-curve-getDistAtParam (list ename endparam))))

(defun c:TLEN (/ ss i e typ len total count failed types pair)
  (princ "\nTLEN: select lines, polylines, arcs, circles, ellipses or splines.")
  (setq ss (ssget '((0 . "LINE,LWPOLYLINE,POLYLINE,ARC,CIRCLE,ELLIPSE,SPLINE")))
        i 0 total 0.0 count 0 failed 0 types nil)
  (if (not ss)
    (princ "\nTLEN: nothing selected.")
    (progn
      (repeat (sslength ss)
        (setq e (ssname ss i) i (1+ i)
              typ (cdr (assoc 0 (entget e)))
              len (tlen:curve-length e))
        (if (and len (numberp len))
          (progn
            (setq total (+ total len) count (1+ count))
            (if (setq pair (assoc typ types))
              (setq types (subst (cons typ (1+ (cdr pair))) pair types))
              (setq types (cons (cons typ 1) types))))
          (setq failed (1+ failed))))
      (princ (strcat "\nTLEN: " (itoa count) " objects, total length = "
                     (rtos total 2 4) " drawing units."))
      (foreach pair (reverse types)
        (princ (strcat "\n  " (car pair) ": " (itoa (cdr pair)))))
      (if (> failed 0)
        (princ (strcat "\n  (" (itoa failed)
                       " object(s) could not be measured and were skipped.)")))))
  (princ))

(princ "\nTotalLength loaded. Type TLEN to sum curve lengths.")
(princ)
